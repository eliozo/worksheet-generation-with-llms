import copy

from rdflib import Graph, Namespace, URIRef, Literal, RDF, XSD
# from rdflib.namespace import RDF, FOAF, SKOS, XSD
import csv
import re
import rdflib
import requests
import urllib3

from scripts.rdfgen.csv_to_question_types import question_types_graph, read_rows

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

eliozo_ns = "http://www.dudajevagatve.lv/eliozo#"

RDF_NS = "http://www.w3.org/1999/02/22-rdf-syntax-ns#"
SKOS = "http://www.w3.org/2004/02/skos/core#"

def getGoogleSpreadsheet(url_spreadsheet, csv_file_name): # Funkcija, kas iegūst Google Spreadsheet dokumentu ar olimpiāžu uzdevumu datiem
    # URL_GOOGLE_SPREADSHEET = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vQvAsYeFYhuFLmLgtMiYFeQFeeO4e0DgteRXRg1zpQ2iMcWZr-mIgdyDYnh1IoKq4l5v9C-JAE1-Qcy/pub?output=csv'
    # URL_GOOGLE_SPREADSHEET = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vQvAsYeFYhuFLmLgtMiYFeQFeeO4e0DgteRXRg1zpQ2iMcWZr-mIgdyDYnh1IoKq4l5v9C-JAE1-Qcy/pub?gid=462395741&single=true&output=csv'
    response = requests.get(url_spreadsheet)
    with open(csv_file_name, "wb") as file: 
        file.write(response.content)

# The Google Sheets behind these exports have gained columns over time
# (TitleEn, DescriptionEn, SeeAlso, ...), so column positions cannot be hard-coded. Resolve them from the
# header row instead, falling back to the historic fixed layout.
LEVEL_COLUMN = re.compile(r'^L\d+$')

HISTORIC_LEVEL_COUNT = {'topics': 5, 'domains': 3, 'methods': 2, 'concepts': 2}


def resolveColumns(header, class_name):
    """Return (num_count, id_col, name_col, description_col) for this sheet."""
    num_count = 0
    while num_count < len(header) and LEVEL_COLUMN.match(header[num_count].strip()):
        num_count += 1

    if num_count == 0:
        # No recognisable header - assume the original fixed layout.
        num_count = HISTORIC_LEVEL_COUNT[class_name]
        return num_count, num_count, num_count + 1, num_count + 2

    by_name = {name.strip(): i for i, name in enumerate(header)}

    def pick(names, default):
        for name in names:
            if name in by_name:
                return by_name[name]
        return default

    id_col = pick(['Label'], num_count)
    name_col = pick(['TitleLv', 'ShortNameLv', 'TitleEn'], num_count + 1)
    description_col = pick(['DescriptionLv', 'DescriptionEn'], num_count + 2)
    return num_count, id_col, name_col, description_col


def readCSVfile(csv_file_name, g, class_name):
    with open(csv_file_name, 'r', encoding='utf-8') as file:
        csv_data = list(csv.reader(file, delimiter=','))

    if not csv_data:
        print(f'WARNING: {csv_file_name} is empty')
        return

    num_count, id_col, name_col, description_col = resolveColumns(csv_data[0], class_name)
    label_nums = list(reversed(range(num_count)))
    num_zeroes = '.'.join(['0'] * num_count)

    # Two passes: the rows are not guaranteed to list a parent before its
    # children, so collect every numeric id -> label first.
    label_dictionary = dict()
    for line_count, row in enumerate(csv_data, start=1):
        if line_count == 1:
            continue
        try:
            topic_numeric_id = [int(i) for i in row[0:num_count]]
        except Exception:
            continue
        label_dictionary['.'.join([str(i) for i in topic_numeric_id])] = row[id_col]

    for line_count, row in enumerate(csv_data, start=1):
        if line_count == 1:
            continue
        try:
            topic_numeric_id = [int(i) for i in row[0:num_count]]
        except Exception as e:
            print(f"Error processing line {line_count}: {e}")
            continue

        last_non_zero = 0
        for nnum in label_nums:
            if topic_numeric_id[nnum] != 0:
                last_non_zero = nnum
                break

        topic_id = row[id_col]
        topic_prefLabel = row[id_col]
        topic_name = row[name_col]
        topic_description = row[description_col]
        current_label = '.'.join([str(i) for i in topic_numeric_id])
        parent_topic_id = copy.copy(topic_numeric_id)
        parent_topic_id[last_non_zero] = 0
        parent_id_str = '.'.join([str(i) for i in parent_topic_id])
        if parent_id_str == num_zeroes:
            parent_label = ''
        else:
            parent_label = label_dictionary.get(parent_id_str, '')
            if parent_label == '':
                print(f"WARNING: line {line_count} ({current_label} = {topic_id}) "
                      f"has no parent row {parent_id_str}; skipping broader/narrower")

        addToRdfGraph(g,
                        class_name,
                        current_label,
                        topic_id,
                        topic_description,
                        topic_prefLabel,
                        topic_name,
                        parent_label)
        if class_name == 'concepts':
            addConceptProperties(g, dict(zip(csv_data[0], row)))


# Columns of the concepts sheet that the other SKOS sheets do not have.
# Column "Notes" is for editors only and is not exported.
CONCEPT_TEXT_COLUMNS = {
    'TitleEn': ('termEN', 'en'), 'TitleLt': ('termLT', 'lt'),
    'DescriptionEn': ('descEN', 'en'), 'DescriptionLt': ('descLT', 'lt'),
}
CONCEPT_REF_COLUMNS = {
    'TopicRefs': 'typicalTopic', 'MethodRefs': 'typicalMethod', 'GenreRefs': 'typicalGenre',
}


def addConceptProperties(g, row):
    """Add the concept-specific columns; *row* maps column names to cell values."""
    def values(column):
        return [v.strip() for v in (row.get(column) or '').split(';') if v.strip()]

    concept = rdflib.URIRef(eliozo_ns + row['Label'])
    for column, (prop, lang) in CONCEPT_TEXT_COLUMNS.items():
        if row.get(column):
            g.add((concept, rdflib.URIRef(eliozo_ns + prop), Literal(row[column], lang=lang)))
    for column, prop in CONCEPT_REF_COLUMNS.items():
        for ref in values(column):
            g.add((concept, rdflib.URIRef(eliozo_ns + prop), rdflib.URIRef(eliozo_ns + ref)))
    if row.get('Domain'):
        g.add((concept, rdflib.URIRef(eliozo_ns + 'conceptDomain'), Literal(row['Domain'])))
    if row.get('L2') == '0':
        # A group is only a heading: problems and solutions never refer to it
        g.add((concept, rdflib.URIRef(eliozo_ns + 'assignable'), Literal(False)))
    for ref in values('SeeAlso'):
        related = rdflib.URIRef(eliozo_ns + ref)
        g.add((concept, rdflib.URIRef(SKOS + 'related'), related))
        g.add((related, rdflib.URIRef(SKOS + 'related'), concept))
    for legacy in values('LegacyIDs'):
        # Former CamelCase names were never nodes; the older list used TRM-<hyphenated-id>
        if legacy[0].islower():
            g.add((rdflib.URIRef(eliozo_ns + 'TRM-' + legacy),
                   rdflib.URIRef('http://purl.org/dc/terms/isReplacedBy'), concept))


# topicDescription ir string mainīgais, kurā glabājas RDF objekta vērtība
def addToRdfGraph(g, class_name, numeric_id, topicID, topicDescription, prefLabel, topicName, parentTopicID):
    
    propNames = {
        'topics': {
            'number': 'topicNumber', 
            'id': 'topicID', 
            'description': 'topicDescription',
            'name': 'topicName',
            'class': 'Topic'
        }, 
        'methods': {
            'number': 'methodNumber', 
            'id': 'methodID', 
            'description': 'methodDescription',
            'name': 'methodName',
            'class': 'Method'
        }, 
        'domains': {
            'number': 'domainNumber', 
            'id': 'domainID', 
            'description': 'domainDescription',
            'name': 'domainName',
            'class': 'Domain'
        },
        'concepts': {
            'number': 'conceptNumber',
            'id': 'conceptID',
            'description': 'descLV',
            'name': 'termLV',
            'class': 'Concept',
            'lang': {'id': 'en', 'description': 'lv', 'name': 'lv'}
        }
    }
    # Language tags of the literals (only concepts have them)
    lang = propNames[class_name].get('lang', {})

    topicNode = rdflib.URIRef(eliozo_ns+topicID) # RDF subjekts
    topic_numeric_id_property = rdflib.URIRef(eliozo_ns + propNames[class_name]['number']) # 1 0 0 0
    topic_sorter_l1_property = rdflib.URIRef(eliozo_ns + 'sorter_L1')
    topic_sorter_l2_property = rdflib.URIRef(eliozo_ns + 'sorter_L2')
    topic_sorter_l3_property = rdflib.URIRef(eliozo_ns + 'sorter_L3')
    topic_sorter_l4_property = rdflib.URIRef(eliozo_ns + 'sorter_L4')
    topic_sorter_l5_property = rdflib.URIRef(eliozo_ns + 'sorter_L5')

    topic_id_property = rdflib.URIRef(eliozo_ns + propNames[class_name]['id']) # alg.expr
    topic_description_property = rdflib.URIRef(eliozo_ns + propNames[class_name]['description']) # Fiksēts URL, kas apraksta RDF predikātu
    topic_name_property = rdflib.URIRef(eliozo_ns + propNames[class_name]['name'])
    topic_rdf_type_property = rdflib.URIRef(RDF_NS+'type')
    topic_prefLabel_property = rdflib.URIRef(SKOS+'prefLabel')
    topic_broader_property = rdflib.URIRef(SKOS+'broader')
    topic_narrower_property = rdflib.URIRef(SKOS+'narrower')
    topic_description_object = rdflib.term.Literal(topicDescription, lang=lang.get('description'))
    g.add((topicNode, topic_id_property, rdflib.term.Literal(topicID, lang=lang.get('id'))))
    g.add((topicNode, topic_description_property, topic_description_object))
    g.add((topicNode, topic_name_property, rdflib.term.Literal(topicName, lang=lang.get('name'))))
    g.add((topicNode, topic_rdf_type_property, rdflib.URIRef(eliozo_ns+propNames[class_name]['class'])))
    g.add((topicNode, topic_numeric_id_property, rdflib.term.Literal(numeric_id)))
    # Add levels L1, L2 (possibly also L3-L5) as integers
    sorter_properties = [topic_sorter_l1_property, topic_sorter_l2_property,
                         topic_sorter_l3_property, topic_sorter_l4_property,
                         topic_sorter_l5_property]
    sorters = [int(num) for num in numeric_id.split(".")]
    for level, value in enumerate(sorters[:len(sorter_properties)]):
        g.add((topicNode, sorter_properties[level], rdflib.term.Literal(value, datatype=XSD.integer)))
    g.add((topicNode, topic_prefLabel_property, rdflib.term.Literal(prefLabel)))
    if parentTopicID != '':
        parent_topic_node = rdflib.URIRef(eliozo_ns+parentTopicID)
        g.add((topicNode, topic_broader_property, parent_topic_node)) # bērns iedur vecākam
        g.add((parent_topic_node, topic_narrower_property, topicNode)) # vecāks iedur bērnam
    

def produceCSVtoRDF(csv_file_name, out_file, class_name): # Pārveido CSV failu par RDF failu
    global SKOS
    if class_name in ('questionTypes', 'responseTypes'):
        # These sheets have texts in two languages and more columns than the others
        question_types_graph(read_rows(csv_file_name), class_name).serialize(destination=out_file)
        return
    g = rdflib.Graph()
    g.bind("skos", SKOS)
    g.bind("eliozo", eliozo_ns)
    # f = open(in_file)
    readCSVfile(csv_file_name, g, class_name)
    g.serialize(destination=out_file)

# if __name__ == '__main__':
#     TOPIC_URL = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vQvAsYeFYhuFLmLgtMiYFeQFeeO4e0DgteRXRg1zpQ2iMcWZr-mIgdyDYnh1IoKq4l5v9C-JAE1-Qcy/pub?gid=462395741&single=true&output=csv'
#     TOPIC_FILE = 'resources/spreadsheet_topic_skos.csv'
#     TOPIC_OUT = 'resources/skos_topic.ttl'

#     METHOD_URL = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vQvAsYeFYhuFLmLgtMiYFeQFeeO4e0DgteRXRg1zpQ2iMcWZr-mIgdyDYnh1IoKq4l5v9C-JAE1-Qcy/pub?gid=1894093694&single=true&output=csv'
#     METHOD_FILE = 'resources/spreadsheet_method_skos.csv'
#     METHOD_OUT = 'resources/skos_method.ttl'

#     SUBDOMAIN_URL = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vQvAsYeFYhuFLmLgtMiYFeQFeeO4e0DgteRXRg1zpQ2iMcWZr-mIgdyDYnh1IoKq4l5v9C-JAE1-Qcy/pub?gid=1943031484&single=true&output=csv'
#     SUBDOMAIN_FILE = 'resources/spreadsheet_subdomain_skos.csv'
#     SUBDOMAIN_OUT = 'resources/skos_subdomain.ttl'

#     getGoogleSpreadsheet(TOPIC_URL, TOPIC_FILE) 
#     produceCSVtoRDF(in_file=TOPIC_FILE, out_file=TOPIC_OUT, class_name='topic')

#     getGoogleSpreadsheet(METHOD_URL, METHOD_FILE) 
#     produceCSVtoRDF(in_file=METHOD_FILE, out_file=METHOD_OUT, class_name='method')

#     getGoogleSpreadsheet(SUBDOMAIN_URL, SUBDOMAIN_FILE) 
#     produceCSVtoRDF(in_file=SUBDOMAIN_FILE, out_file=SUBDOMAIN_OUT, class_name='domain')


class CsvToSkos:
    url = 'NA'
    class_name = 'NA'
    
    def __init__(self, csv_url, class_name):
        self.url = csv_url
        self.class_name = class_name

    def export_to_turtle(self, output):
        # Replace "ttl" with "csv" extension:
        idx = output.rfind(".")
        file_no_extension = output[0:idx] if idx > 0 else output
        csv_file_name = f"{file_no_extension}.csv"
        getGoogleSpreadsheet(self.url, csv_file_name)
        produceCSVtoRDF(csv_file_name, output, self.class_name)