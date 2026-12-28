"""Convert the problems.ru topic tree to Turtle.

The "problemsru" tab of the "Eliozo metadata" workbook has the columns
L1, ..., L6, TopicID, Title, Description, TranslateTo, Links. Every row becomes an
eliozo:TopicProblemsRu (not eliozo:Topic, which is our own topic tree), e.g.

    eliozo:wordProblemsWork a eliozo:TopicProblemsRu ;
        eliozo:topicID "wordProblemsWork" ;
        eliozo:problemsRuNumber "1.4.3.0.0.0" ;
        eliozo:sorter_L1 1 ; eliozo:sorter_L2 4 ; ... ; eliozo:sorter_L6 0 ;
        eliozo:topicTitle "Teksta uzdevumi par darbu" ;
        eliozo:topicDescription "Teksta uzdevumi par darbu" ;
        eliozo:topicLink "https://problems.ru/view_by_subject_new.php?parent=93" ;
        skos:prefLabel "wordProblemsWork" ;
        skos:broader eliozo:wordProblems .

The number is not called topicNumber: the topic index of the website shows every
node that has both a topicID and a topicNumber. TranslateTo (our own label for the
same thing, or several separated by ";") is kept as text in eliozo:translateTo.
"""

import rdflib
from rdflib import Literal, RDF, SKOS

from scripts.rdfgen.csv_hierarchy import ELIOZO, add_hierarchy, download_rows

TEXT_COLUMNS = {
    'TopicID': 'topicID',
    'Title': 'topicTitle',
    'Description': 'topicDescription',
    'Links': 'topicLink',
}


def problemsru_graph(rows):
    g = rdflib.Graph()
    g.bind('eliozo', ELIOZO)
    g.bind('skos', SKOS)
    for row in rows:
        node = ELIOZO[row['TopicID'].strip()]
        g.add((node, RDF.type, ELIOZO.TopicProblemsRu))
        g.add((node, SKOS.prefLabel, Literal(row['TopicID'].strip())))
        for column, prop in TEXT_COLUMNS.items():
            if row[column].strip():
                g.add((node, ELIOZO[prop], Literal(row[column].strip())))
        for label in row['TranslateTo'].split(';'):
            if label.strip():
                g.add((node, ELIOZO.translateTo, Literal(label.strip())))
    add_hierarchy(g, rows, 'TopicID', 'problemsRuNumber')
    return g


class CsvToProblemsru:
    def __init__(self, csv_url):
        self.url = csv_url

    def export_to_turtle(self, output):
        problemsru_graph(download_rows(self.url, output)).serialize(destination=output)
