"""The list of models is saved as CSV and exported to Turtle."""
from rdflib import Graph, Literal, Namespace, RDF

from scripts.eliozo_client import EliozoClient
from scripts.rdfgen import csv_hierarchy

E = Namespace('http://www.dudajevagatve.lv/eliozo#')
HEADER = 'Label,TitleLv,TitleEn,DescriptionLv,Domain,ModelGroup,GradeLevel,MethodRef,TopicRefs,ConceptRefs,Notes'
SPEED = 'MDL_Speed,Ceļš,Distance,"$s = vt$, kustība",Alg,Functions,GR_4_6,MTH_A,instanceOf:T1;usedIn:T2,C1;C2,Bija: Speed.'


def export(tmp_path, monkeypatch, sheet):
    def download(url, csv_file_name):
        with open(csv_file_name, 'w', encoding='utf-8') as f:
            f.write(sheet)
    monkeypatch.setattr(csv_hierarchy, 'download_csv', download)
    target = tmp_path / 'models.ttl'
    status, _ = EliozoClient('NA', 'NA', 'NA').metadata_to_turtle('https://example.org', 'models', str(target))
    assert status == 0
    assert (tmp_path / 'models.csv').read_text(encoding='utf-8') == sheet
    return Graph().parse(str(target))


def test_every_column_is_exported(tmp_path, monkeypatch):
    g = export(tmp_path, monkeypatch, '\n'.join([HEADER, SPEED]))
    assert set(g.predicate_objects(E.MDL_Speed)) == {
        (RDF.type, E.Model), (E.modelID, Literal('MDL_Speed')),
        (E.modelName, Literal('Ceļš', lang='lv')), (E.modelName, Literal('Distance', lang='en')),
        (E.modelDescription, Literal('$s = vt$, kustība', lang='lv')),
        (E.modelDomain, Literal('Alg')), (E.modelGroup, Literal('Functions')),
        (E.modelGradeLevel, Literal('GR_4_6')), (E.modelMethod, E.MTH_A),
        (E.modelInstanceOfTopic, E.T1), (E.modelUsedInTopic, E.T2),
        (E.modelConcept, E.TRM_C1), (E.modelConcept, E.TRM_C2), (E.modelNotes, Literal('Bija: Speed.')),
    }
