// Copies the problem images to the Nginx static directory, without rebuilding
// the RDF store (load_rdf.groovy does both). Which images: those at the top level
// of every directory listed in scripts/setup/rdf_problems.yaml -- the same list
// that decides which problems are converted to Turtle. Nginx serves the directory
// as /static/eliozo/images/ (eliozo-setup REQUEST006).
pipeline {
    agent any

    environment {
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
                }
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

        // The problem repositories (kapsitis/math, ...) are cloned sparsely by the
        // importer itself, with the repository and branch given in rdf_problems.yaml.
        stage('Copy PNG images to Nginx static directory') {
            steps {
                dir("qualification-project/eliozoapp") {
                    sh "${env.PYTHON_PATH} -m eliozo_dao.import_problems --source git --images-only --images-dir '${env.IMAGES_DEST}'"
                }
                sh '''
                    DEST_COUNT=$(find "${IMAGES_DEST}" -maxdepth 1 -name '*.png' | wc -l)
                    echo "Destination now contains ${DEST_COUNT} PNG files"
                '''
            }
        }
    }
}
