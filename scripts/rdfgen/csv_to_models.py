"""Convert the list of models to Turtle.

Every row of the "models" tab of the "Eliozo metadata" workbook becomes an
eliozo:Model, e.g.

    eliozo:MDL_DistanceTimeSpeed a eliozo:Model ;
        eliozo:modelID "MDL_DistanceTimeSpeed" ;
        eliozo:modelName "Ceļš = ātrums × laiks"@lv, "Distance equals speed times time"@en ;
        eliozo:modelDescription "Klasiskais kustības modelis ..."@lv ;
        eliozo:modelDomain "Alg" ;
        eliozo:modelGroup "Functions" ;
        eliozo:modelGradeLevel "GR_4_6" ;
        eliozo:modelMethod eliozo:MTH_AlgebraicModel ;
        eliozo:modelInstanceOfTopic eliozo:AlgebraicTransformations ;
        eliozo:modelUsedInTopic eliozo:FormingEquations ;
        eliozo:modelConcept eliozo:TRM_MotionSpeedTime ;
        eliozo:modelNotes "Bija: DistanceTimeSpeed." .

TopicRefs holds "instanceOf:Topic" and "usedIn:Topic"; ConceptRefs holds concept labels
without "TRM_". The models are a flat list, not a SKOS hierarchy: ModelGroup is plain text
that only groups the models in the user interface, independently of Domain.
"""

import re

import rdflib
from rdflib import Literal, RDF

from scripts.rdfgen.csv_hierarchy import ELIOZO, download_rows

# Column without the language suffix -> property; e.g. TitleLv, TitleEn, TitleLt
LANGUAGE_COLUMN = re.compile(r'(Title|Description)(Lv|En|Lt)')
LANGUAGE_PROPERTIES = {'Title': 'modelName', 'Description': 'modelDescription'}
TEXT_COLUMNS = {
    'Label': 'modelID',
    'Domain': 'modelDomain',
    'ModelGroup': 'modelGroup',
    'GradeLevel': 'modelGradeLevel',
    'Notes': 'modelNotes',
}
TOPIC_PROPERTIES = {'instanceOf': 'modelInstanceOfTopic', 'usedIn': 'modelUsedInTopic'}


def models_graph(rows):
    g = rdflib.Graph()
    g.bind('eliozo', ELIOZO)
    ignored = set()
    for row in rows:
        label = (row['Label'] or '').strip()
        node = ELIOZO[label]
        g.add((node, RDF.type, ELIOZO.Model))
        for column, cell in row.items():
            cell = (cell or '').strip()
            if not column or not cell:
                continue
            references = [ref.strip() for ref in cell.split(';') if ref.strip()]
            language_column = LANGUAGE_COLUMN.fullmatch(column)
            if language_column:
                prop, lang = LANGUAGE_PROPERTIES[language_column[1]], language_column[2].lower()
                g.add((node, ELIOZO[prop], Literal(cell, lang=lang)))
            elif column in TEXT_COLUMNS:
                g.add((node, ELIOZO[TEXT_COLUMNS[column]], Literal(cell)))
            elif column == 'MethodRef':
                for ref in references:
                    g.add((node, ELIOZO.modelMethod, ELIOZO[ref]))
            elif column == 'ConceptRefs':
                for ref in references:
                    g.add((node, ELIOZO.modelConcept, ELIOZO['TRM_' + ref.removeprefix('TRM_')]))
            elif column == 'TopicRefs':
                for ref in references:
                    kind, _, topic = ref.partition(':')
                    if kind in TOPIC_PROPERTIES and topic.strip():
                        g.add((node, ELIOZO[TOPIC_PROPERTIES[kind]], ELIOZO[topic.strip()]))
                    else:
                        print(f"WARNING: {label}: TopicRefs '{ref}' is not instanceOf:... or usedIn:...")
            else:
                ignored.add(column)
    if ignored:
        print(f"WARNING: columns of the models sheet that are not exported: {sorted(ignored)}")
    return g


class CsvToModels:
    def __init__(self, csv_url):
        self.url = csv_url

    def export_to_turtle(self, output):
        models_graph(download_rows(self.url, output)).serialize(destination=output)
