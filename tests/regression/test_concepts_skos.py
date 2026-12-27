"""The concepts sheet is exported by csv_to_skos.py as eliozo:Concept nodes."""
from rdflib import Graph, Literal, Namespace, RDF
from rdflib.namespace import DCTERMS, SKOS

from scripts.rdfgen.csv_to_skos import produceCSVtoRDF

E = Namespace('http://www.dudajevagatve.lv/eliozo#')
SHEET = '''L1,L2,Label,TitleLv,TitleEn,TitleLt,DescriptionLv,DescriptionEn,DescriptionLt,Domain,TopicRefs,MethodRefs,GenreRefs,SeeAlso,LegacyIDs,Notes
2,0,TRM_Divisibility,Dalāmība,Divisibility,Dalumas,a,b,c,NT,,,,,,
2,2,TRM_PrimeNumbers,Pirmskaitļi,Prime numbers,Pirminiai,d,e,f,NT,Primes;Other,,DOM_PrimeFactors,TRM_Composite,primes;OldPrimes,private note
2,3,TRM_Composite,Salikti,Composite numbers,Sudėtiniai,g,h,i,NT,,,,,,
'''


def test_concepts_export(tmp_path):
    source, target = tmp_path / 'c.csv', tmp_path / 'c.ttl'
    source.write_text(SHEET, encoding='utf-8')
    produceCSVtoRDF(str(source), str(target), 'concepts')
    g = Graph().parse(str(target))
    group, prime = E.TRM_Divisibility, E.TRM_PrimeNumbers

    assert set(g.subjects(RDF.type, E.Concept)) == {group, prime, E.TRM_Composite}
    assert g.value(prime, E.termLV) == Literal('Pirmskaitļi', lang='lv')
    assert g.value(prime, E.termEN) == Literal('Prime numbers', lang='en')
    assert g.value(prime, E.descLT) == Literal('f', lang='lt')
    assert g.value(prime, E.sorter_L2).toPython() == 2
    assert (prime, SKOS.broader, group) in g and (group, SKOS.narrower, prime) in g
    assert set(g.objects(prime, E.typicalTopic)) == {E.Primes, E.Other}
    assert (E.TRM_Composite, SKOS.related, prime) in g
    assert g.value(group, E.assignable) == Literal(False)
    assert g.value(prime, E.assignable) is None
    assert list(g.subject_objects(DCTERMS.isReplacedBy)) == [(E['TRM-primes'], prime)]
    assert 'private note' not in target.read_text(encoding='utf-8')
