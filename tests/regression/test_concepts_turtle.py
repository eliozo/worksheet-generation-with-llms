"""statementConcept / solutionConcept / method in Markdown metadata become links to concepts and methods."""
import os
import sys

import rdflib

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from scripts.markdown_proc.mdchunk_reader import markdown_md_to_turtle, ELIOZO as E

CONTENT = """
# <lo-sample/> LV.AMO.2022B.10.1

Pierādīt ...

<small>

* questionType:QTY_Prove
* domain:NT
* statementConcept:TRM_PositiveIntegers,TRM_DigitSum
* solutionConcept:1:TRM_PrimeNumbers
* solutionConcept:2:TRM_PrimeNumbers, TRM_GCD
* solutionConcept:3:TRM_LCM
* method:1:MTH_Pigeonhole
* method:2:MTH_InductionStrong, MTH_InvariantFixed
* method:3:MTH_Counting
* concepts:primes
* _hasSolutionConcept: Invariant

</small>

## Atrisinājums-1

Pirmais.

## Atrisinājums-2

Otrais.
"""


def test_concepts(tmp_path, capsys):
    md, ttl = tmp_path / 'content_lv.md', tmp_path / 'content_lv.ttl'
    md.write_text(CONTENT, encoding='utf-8')
    markdown_md_to_turtle(str(md), str(ttl), 'lv', True)
    g = rdflib.Graph().parse(str(ttl))
    problem = E['LV.AMO.2022B.10.1']

    assert set(g.subject_objects(E.statementConcept)) == {
        (problem, E.TRM_PositiveIntegers), (problem, E.TRM_DigitSum)}
    assert set(g.subject_objects(E.solutionConcept)) == {
        (E['SOLN.LV.AMO.2022B.10.1.SUB1'], E.TRM_PrimeNumbers),
        (E['SOLN.LV.AMO.2022B.10.1.SUB2'], E.TRM_PrimeNumbers),
        (E['SOLN.LV.AMO.2022B.10.1.SUB2'], E.TRM_GCD)}

    # Former keys and a solution that does not exist: a warning, nothing in RDF
    assert not list(g.subject_objects(E.concepts)) and not list(g.subject_objects(E._hasSolutionConcept))
    out = capsys.readouterr().out
    assert "'concepts'" in out and "'_hasSolutionConcept'" in out and "solutionConcept '3'" in out


def test_methods_of_solutions(tmp_path, capsys):
    md, ttl = tmp_path / 'content_lv.md', tmp_path / 'content_lv.ttl'
    md.write_text(CONTENT, encoding='utf-8')
    markdown_md_to_turtle(str(md), str(ttl), 'lv', True)
    g = rdflib.Graph().parse(str(ttl))
    problem = E['LV.AMO.2022B.10.1']
    first, second = E['SOLN.LV.AMO.2022B.10.1.SUB1'], E['SOLN.LV.AMO.2022B.10.1.SUB2']

    # The problem has the methods of all its solutions
    assert set(g.subject_objects(E.method)) == {
        (first, E.MTH_Pigeonhole), (second, E.MTH_InductionStrong), (second, E.MTH_InvariantFixed),
        (problem, E.MTH_Pigeonhole), (problem, E.MTH_InductionStrong), (problem, E.MTH_InvariantFixed)}
    assert "method '3'" in capsys.readouterr().out
