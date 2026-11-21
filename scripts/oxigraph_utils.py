"""Oxigraph access for eliozo_client.py and the OpenAI function agent.

Store maintenance (create / drop / bulk-load Turtle) is NOT implemented here:
it is delegated to ``eliozo_dao.load_rdf`` in the sibling
``qualification-project`` checkout, so the Flask app's loader and
``eliozo_client.py`` share one implementation.

Store names: ``public`` is the store the Flask app serves (``OXIGRAPH_DB_PATH``,
default ``qualification-project/eliozoapp/data/oxigraph_db``); any other value
is treated as a path to a store directory.

The ``eliozoapp`` directory is located via ``ELIOZOAPP_ROOT`` (default:
``../qualification-project/eliozoapp`` next to this repository).
"""

import json
import os
import sys

PUBLIC_STORE = "public"

_DEFAULT_ELIOZOAPP_ROOT = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..",
    "qualification-project", "eliozoapp"))


def _load_rdf_module():
    """Import ``eliozo_dao.load_rdf`` lazily, so ``.env`` values
    (``OXIGRAPH_DB_PATH``, ``ELIOZOAPP_ROOT``) loaded by the caller apply."""
    root = os.environ.get("ELIOZOAPP_ROOT", _DEFAULT_ELIOZOAPP_ROOT)
    if not os.path.isdir(os.path.join(root, "eliozo_dao")):
        raise RuntimeError(
            f"eliozo_dao not found under {root!r}. Check out qualification-project "
            "next to worksheet-generation-with-llms or set ELIOZOAPP_ROOT.")
    if root not in sys.path:
        sys.path.insert(0, root)
    from eliozo_dao import load_rdf
    return load_rdf


class OxigraphUtils:

    def __init__(self, store=PUBLIC_STORE):
        self.store = store
        self._load_rdf = _load_rdf_module()
        self.store_path = self._load_rdf.resolve_store_path(store)

    def drop_store(self):
        if self._load_rdf.drop_store(self.store_path):
            print(f"Store '{self.store}' deleted ({self.store_path}).")
            return True
        print(f"Store '{self.store}' does not exist ({self.store_path}); nothing to drop.")
        return False

    def create_store(self):
        if self._load_rdf.create_store(self.store_path):
            print(f"Store '{self.store}' created ({self.store_path}).")
            return True
        print(f"Store '{self.store}' already exists ({self.store_path}).")
        return False

    def ingest(self, sources):
        """Load Turtle files and/or every ``*.ttl`` of the given directories."""
        ttl_files = self._load_rdf.collect_ttl_files(sources)
        if not ttl_files:
            print("No .ttl files found in: " + ", ".join(sources), file=sys.stderr)
            return [], []
        return self._load_rdf.load_ttl_files(self.store_path, ttl_files)

    def execute_query(self, query):
        """Run a SPARQL SELECT/ASK query; return the SPARQL 1.1 JSON results as a dict."""
        from pyoxigraph import QueryResultsFormat, Store
        if not self._load_rdf.is_store_dir(self.store_path):
            raise RuntimeError(
                f"Oxigraph store '{self.store}' not found at {self.store_path!r}. "
                "Load it first:  python eliozo_client.py ingest-rdf "
                f"{self.store} <turtle-directory>")
        store = Store.read_only(self.store_path)
        results = store.query(query)
        return json.loads(results.serialize(format=QueryResultsFormat.JSON).decode("utf-8"))

    @staticmethod
    def build_filtering_query(filters):
        prefixes = """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
        PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
        PREFIX eliozo: <http://www.dudajevagatve.lv/eliozo#>
        """
        select_clause = "SELECT ?problemid ?text WHERE {"
        where_clauses = [
            "?problem eliozo:problemID ?problemid ;",
            "eliozo:problemText ?text ;",
        ]
        if filters.get("grade"):
            grades = " ".join(str(grade) for grade in filters["grade"])
            where_clauses.append(f"eliozo:suggestedGrade {grades} ;")
        if filters.get("domain"):
            domains = " ".join(f'"{domain}"' for domain in filters["domain"])
            where_clauses.append(f"eliozo:domain {domains} ;")
        if filters.get("method"):
            method = filters["method"][0]
            where_clauses.append("eliozo:method ?mymethod ;")
            where_clauses.append(f"?mymethod skos:broader* eliozo:{method} .")
        return f"{prefixes}\n{select_clause}\n" + "\n".join(where_clauses) + "\n}"
