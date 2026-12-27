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


RESPONSES = '''L1,Label,TitleLv,TitleEn,QuestionLv,QuestionEn,OtherQuestionsLv,OtherQuestionsEn,RequiredPartsLv,RequiredPartsEn,DescriptionLv,DescriptionEn,SeeAlso
2,RSP_SolutionBrief,Lv1,En1,Lv2,En2,Lv3,En3,Lv4,En4,Lv5,En5,
7,RSP_AnswerYesNo,Jā vai nē,Yes or No,a,b,c,d,e,f,g,h,RSP_SolutionBrief
'''


def test_response_types_export(tmp_path, monkeypatch):
    def download(url, csv_file_name):
        with open(csv_file_name, 'w', encoding='utf-8') as f:
            f.write(RESPONSES)
    monkeypatch.setattr(csv_to_skos, 'getGoogleSpreadsheet', download)
    target = tmp_path / 'responseTypes.ttl'
    status, _ = EliozoClient('NA', 'NA', 'NA').metadata_to_turtle('https://example.org', 'responseTypes', str(target))

    assert status == 0
    assert (tmp_path / 'responseTypes.csv').read_text(encoding='utf-8') == RESPONSES
    g = Graph().parse(str(target))
    assert set(g.subjects(RDF.type, E.ResponseType)) == {E.RSP_SolutionBrief, E.RSP_AnswerYesNo}
    assert (E.RSP_AnswerYesNo, E.sorter_L1, Literal(7)) in g
    assert (E.RSP_AnswerYesNo, SKOS.related, E.RSP_SolutionBrief) in g
    for prop, lv, en in [('Name', 'Lv1', 'En1'), ('Canonical', 'Lv2', 'En2'), ('OtherForms', 'Lv3', 'En3'),
                         ('RequiredParts', 'Lv4', 'En4'), ('Description', 'Lv5', 'En5')]:
        assert set(g.objects(E.RSP_SolutionBrief, E['responseType' + prop])) == {
            Literal(lv, lang='lv'), Literal(en, lang='en')}
