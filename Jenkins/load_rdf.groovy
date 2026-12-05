pipeline {
    agent any

    environment {
        // Served by Nginx as /static/eliozo/images/ (see eliozo-setup REQUEST006)
        IMAGES_DEST = '/var/www/html/eliozo/images'
    }

    stages {

        stage('Checkout') {
            steps {
                cleanWs()
                script {
                    env.PYTHON_PATH = env.ELIOZO_PYTHON_ENV
                    if (!env.PYTHON_PATH || "${env.PYTHON_PATH}" == "null") {
                        error("Environment variable ELIOZO_PYTHON_ENV is not set.")
                    }
                    if (!env.OXIGRAPH_DB_PATH || "${env.OXIGRAPH_DB_PATH}" == "null") {
                        error("Environment variable OXIGRAPH_DB_PATH is not set.")
                    }

                    echo("PYTHON_PATH=${env.PYTHON_PATH}")
                    echo("OXIGRAPH_DB_PATH=${env.OXIGRAPH_DB_PATH}")

                    checkout([
                        $class: 'GitSCM',
                        branches: [[name: '*/main']],
                        userRemoteConfigs: [[
                            url: 'https://github.com/eliozo/qualification-project.git'
                        ]],
                        extensions: [
                            [$class: 'RelativeTargetDirectory', relativeTargetDir: 'qualification-project']
                        ]
                    ])

                    checkout([
                        $class: 'GitSCM',
                        branches: [[name: '*/main']],
                        userRemoteConfigs: [[
                            url: 'https://github.com/eliozo/worksheet-generation-with-llms.git'
                        ]],
                        extensions: [
                            [$class: 'RelativeTargetDirectory', relativeTargetDir: 'worksheet-generation-with-llms']
                        ]
                    ])
                }
            }
        }

        stage('Generate metadata TTL files') {
            steps {
                dir("worksheet-generation-with-llms/scripts/setup") {
                    sh "${env.PYTHON_PATH} metadata_export.py"
                }
            }
        }

        // Problems come from the directories listed in
        // worksheet-generation-with-llms/scripts/setup/rdf_problems.yaml (checked
        // out above) -- no longer from the published Google Sheet. The same list
        // decides which images are copied. The importer fails the build if any
        // content file yields no problems, so a bad file cannot silently empty
        // an olympiad year. It also refreshes the Nginx image directory.
        stage('Import problem repositories') {
            steps {
                dir("qualification-project/eliozoapp") {
                    sh "${env.PYTHON_PATH} -m eliozo_dao.import_problems --source git --images-dir '${env.IMAGES_DEST}'"
                }
            }
        }

        stage('Drop existing Oxigraph store') {
            steps {
                sh 'rm -rf "$OXIGRAPH_DB_PATH"'
            }
        }

        stage('Load RDF into Oxigraph') {
            steps {
                dir("qualification-project/eliozoapp") {
                    sh "${env.PYTHON_PATH} -m eliozo_dao.load_rdf"
                }
            }
        }

        // The SPARQL endpoint (eliozo-sparql, eliozo-setup REQUEST022) reopens
        // the rebuilt store by itself a few seconds after loading has finished
        // -- no restart needed (each health request also triggers that check).
        // This stage only confirms it: it waits until /sparql/health reports
        // the new triple count twice in a row (Gunicorn has 2 workers; each
        // reopens on its own). It marks the build UNSTABLE rather than failing
        // it, because the store itself was loaded fine.
        stage('Check SPARQL endpoint') {
            steps {
                script {
                    def expected = sh(returnStdout: true, script:
                        "${env.PYTHON_PATH} -c \"import os, pyoxigraph; print(len(pyoxigraph.Store.read_only(os.environ['OXIGRAPH_DB_PATH'])))\"").trim()
                    echo "Triples in the new store: ${expected}"
                    def status = sh(returnStatus: true, script: """
                        set -u
                        URL=https://eliozo.dudajevagatve.lv/sparql/health
                        CODE=\$(curl -s -o /dev/null -w '%{http_code}' --max-time 20 "\$URL" || true)
                        if [ "\$CODE" = "404" ] || [ "\$CODE" = "000" ]; then
                            echo "No SPARQL endpoint at \$URL (HTTP \$CODE) -- skipping."
                            exit 0
                        fi
                        OK=0
                        for i in \$(seq 1 30); do
                            GOT=\$(curl -s --max-time 20 "\$URL" | sed -n 's/.*"triples": *\\([0-9]*\\).*/\\1/p')
                            echo "attempt \$i: endpoint reports \$GOT triples"
                            if [ "\$GOT" = "${expected}" ]; then OK=\$((OK + 1)); else OK=0; fi
                            [ "\$OK" -ge 2 ] && exit 0
                            sleep 5
                        done
                        exit 1
                    """)
                    if (status != 0) {
                        unstable('The SPARQL endpoint still serves the old data. On the server: ' +
                                 'sudo systemctl restart eliozo-sparql')
                    }
                }
            }
        }
    }
}
