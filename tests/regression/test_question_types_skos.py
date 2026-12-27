"""The questionTypes sheet is saved as CSV and exported to Turtle by CsvToSkos."""
from rdflib import Graph, Literal, Namespace, RDF
from rdflib.namespace import SKOS

from scripts.eliozo_client import EliozoClient
from scripts.rdfgen import csv_to_skos

E = Namespace('http://www.dudajevagatve.lv/eliozo#')
SHEET = '''L1,L2,Label,TitleLv,TitleEn,QuestionLv,QuestionEn,DescriptionLv,DescriptionEn,SeeAlso
1,0,QTY_Find,Atrast,Find,Atrodi …,Find …,a,b,
1,1,QTY_FindAll,Atrast visus,Find All,Atrodi visus …,Find all …,c,d,
'''


def test_question_types_export(tmp_path, monkeypatch):
    def download(url, csv_file_name):
        with open(csv_file_name, 'w', encoding='utf-8') as f:
            f.write(SHEET)
    monkeypatch.setattr(csv_to_skos, 'getGoogleSpreadsheet', download)
    target = tmp_path / 'skos-questionTypes.ttl'
    status, _ = EliozoClient('NA', 'NA', 'NA').metadata_to_turtle('https://example.org', 'questionTypes', str(target))

    assert status == 0
    assert (tmp_path / 'skos-questionTypes.csv').read_text(encoding='utf-8') == SHEET
    g = Graph().parse(str(target))
    assert set(g.subjects(RDF.type, E.Question)) == {E.QTY_Find, E.QTY_FindAll}
    assert (E.QTY_FindAll, SKOS.broader, E.QTY_Find) in g
    assert set(g.objects(E.QTY_FindAll, E.questionName)) == {
        Literal('Atrast visus', lang='lv'), Literal('Find All', lang='en')}
    assert (E.QTY_FindAll, E.questionCanonical, Literal('Find all …', lang='en')) in g
