"""The problems.ru topic tree is saved as CSV and exported to Turtle."""
import pytest
from rdflib import Graph, Literal, Namespace, RDF
from rdflib.namespace import SKOS

from scripts.eliozo_client import EliozoClient
from scripts.rdfgen import csv_hierarchy

E = Namespace('http://www.dudajevagatve.lv/eliozo#')
SHEET = '''L1,L2,L3,L4,L5,L6,TopicID,Title,Description,TranslateTo,Links
7,10,0,0,0,0,pigeonhole,Dirihlē,"Dirihlē, princips",m:A; m:B,https://problems.ru/x?parent=2
7,0,0,0,0,0,methods,Metodes,Metodes,,https://problems.ru/x?parent=1
'''


class Response:
    def __init__(self, text, content_type):
        self.content = text.encode('utf-8')
        self.headers = {'Content-Type': content_type}

    def raise_for_status(self):
        pass


def export(tmp_path, monkeypatch, response):
    monkeypatch.setattr(csv_hierarchy.requests, 'get', lambda url, timeout: response)
    target = tmp_path / 'skos-problemsru.ttl'
    EliozoClient('NA', 'NA', 'NA').metadata_to_turtle('https://example.org', 'problemsru', str(target))
    return Graph().parse(str(target))


def test_problemsru_export(tmp_path, monkeypatch):
    g = export(tmp_path, monkeypatch, Response(SHEET, 'text/csv'))
    assert (tmp_path / 'skos-problemsru.csv').read_text(encoding='utf-8') == SHEET
    assert set(g.subjects(RDF.type, E.TopicProblemsRu)) == {E.methods, E.pigeonhole}
    assert (E.pigeonhole, SKOS.broader, E.methods) in g and (E.methods, SKOS.narrower, E.pigeonhole) in g
    assert (E.pigeonhole, E.problemsRuNumber, Literal('7.10.0.0.0.0')) in g
    assert (E.pigeonhole, E.sorter_L2, Literal(10)) in g
    assert (E.pigeonhole, E.topicDescription, Literal('Dirihlē, princips')) in g
    assert (E.pigeonhole, E.topicLink, Literal('https://problems.ru/x?parent=2')) in g
    assert set(g.objects(E.pigeonhole, E.translateTo)) == {Literal('m:A'), Literal('m:B')}
    # Not part of our own topic tree
    assert not set(g.subjects(RDF.type, E.Topic)) and not set(g.subjects(E.topicNumber))


def test_error_page_does_not_replace_csv(tmp_path, monkeypatch):
    csv_file = tmp_path / 'skos-problemsru.csv'
    csv_file.write_text(SHEET, encoding='utf-8')
    with pytest.raises(ValueError):
        export(tmp_path, monkeypatch, Response('<!DOCTYPE html>', 'text/html; charset=utf-8'))
    assert csv_file.read_text(encoding='utf-8') == SHEET
