"""Convert the question type and response format vocabularies to Turtle.

Two published tabs of the "Eliozo metadata" workbook feed this exporter:

* questionTypes (columns L1, L2, Label, ...): two-level hierarchy. Every row
  becomes an eliozo:Question. A row with L2 = 0 is the group parent of the
  rows with the same L1 (skos:broader / skos:narrower), e.g.

    eliozo:QTY_FindAll a eliozo:Question ;
        eliozo:questionID "QTY_FindAll" ;
        eliozo:questionNumber "1.1" ;
        eliozo:sorter_L1 1 ; eliozo:sorter_L2 1 ;
        eliozo:questionName "Atrast visus atrisinājumus"@lv, "Find All Solutions"@en ;
        eliozo:questionCanonical "Atrodi visus …"@lv, "Find all …"@en ;
        eliozo:questionOtherForms ..., eliozo:questionRequiredParts ...,
        eliozo:questionDescription ... ;
        skos:prefLabel "QTY_FindAll" ;
        skos:broader eliozo:QTY_Find ;
        skos:related eliozo:QTY_FindValue .

* responseTypes (columns L1, Label, ...; no L2): flat list. Every row becomes an
  eliozo:ResponseFormat with the same properties named responseFormat...
  (responseFormatNumber "3", eliozo:sorter_L1 3, no sorter_L2, no hierarchy).

The kind is passed by the caller; there is no Axis column. SeeAlso is free text
(notes, URLs): only tokens that look like vocabulary labels (QTY_..., RSP_...,
MTH_..., i.e. three capitals and an underscore) become skos:related links.
The source can be a local CSV file or a published Google Sheets CSV URL.
"""

import csv
import io
import re

import rdflib
import requests
from rdflib import Literal, Namespace, RDF, SKOS, XSD

ELIOZO = Namespace("http://www.dudajevagatve.lv/eliozo#")

# kind -> (RDF class, property name prefix)
KINDS = {
    'questionTypes': ('Question', 'question'),
    'responseTypes': ('ResponseFormat', 'responseFormat'),
}

# Property suffix -> CSV column prefix; each column exists as ...Lv and ...En
LANGUAGE_COLUMNS = {
    'Name': 'Title',
    'Canonical': 'Question',
    'OtherForms': 'OtherQuestions',
    'RequiredParts': 'RequiredParts',
    'Description': 'Description',
}

VOCABULARY_LABEL = re.compile(r'\b[A-Z]{3}_[A-Za-z0-9]+\b')


def read_rows(source):
    if source.startswith(('http://', 'https://')):
        response = requests.get(source, timeout=30)
        response.raise_for_status()
        text = response.content.decode('utf-8')
    else:
        with open(source, encoding='utf-8') as f:
            text = f.read()
    return list(csv.DictReader(io.StringIO(text)))


def _int(row, column):
    """Integer value of a column, or None if the column is missing or empty."""
    value = (row.get(column) or '').strip()
    return int(value) if value else None


def question_types_graph(rows, kind='questionTypes'):
    cls, prefix = KINDS[kind]
    g = rdflib.Graph()
    g.bind('eliozo', ELIOZO)
    g.bind('skos', SKOS)
    # L1 -> label of the group parent (row with L2 = 0); empty for flat lists
    groups = {str(_int(r, 'L1')): r['Label'].strip()
              for r in rows if _int(r, 'L2') == 0 and r['Label'].strip()}

    for row in rows:
        label = (row.get('Label') or '').strip()
        l1 = _int(row, 'L1')
        if not label or l1 is None:
            continue
        l2 = _int(row, 'L2')
        node = ELIOZO[label]
        g.add((node, RDF.type, ELIOZO[cls]))
        g.add((node, ELIOZO[prefix + 'ID'], Literal(label)))
        g.add((node, ELIOZO[prefix + 'Number'], Literal(f'{l1}' if l2 is None else f'{l1}.{l2}')))
        g.add((node, ELIOZO.sorter_L1, Literal(l1, datatype=XSD.integer)))
        if l2 is not None:
            g.add((node, ELIOZO.sorter_L2, Literal(l2, datatype=XSD.integer)))
        g.add((node, SKOS.prefLabel, Literal(label)))
        for suffix, column in LANGUAGE_COLUMNS.items():
            for lang in ('Lv', 'En'):
                value = (row.get(column + lang) or '').strip()
                if value:
                    g.add((node, ELIOZO[prefix + suffix], Literal(value, lang=lang.lower())))
        if l2 not in (None, 0) and str(l1) in groups:
            parent = ELIOZO[groups[str(l1)]]
            g.add((node, SKOS.broader, parent))
            g.add((parent, SKOS.narrower, node))
        for related in VOCABULARY_LABEL.findall(row.get('SeeAlso') or ''):
            if related != label:
                g.add((node, SKOS.related, ELIOZO[related]))
    return g


class CsvToQuestionTypes:
    def __init__(self, source, kind='questionTypes'):
        if kind not in KINDS:
            raise ValueError(f"kind must be one of {sorted(KINDS)}, got {kind!r}")
        self.source = source
        self.kind = kind

    def export_to_turtle(self, output):
        question_types_graph(read_rows(self.source), self.kind).serialize(destination=output)
