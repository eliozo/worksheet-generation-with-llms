"""Helpers shared by the exporters of published Google Sheets with columns L1, L2, ..."""

import csv
import re

import requests
from rdflib import Literal, Namespace, SKOS, XSD

ELIOZO = Namespace("http://www.dudajevagatve.lv/eliozo#")
LEVEL_COLUMN = re.compile(r'L\d+')


def download_csv(url, csv_file_name):
    """Save a published sheet; an error page never overwrites the previous CSV file."""
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    if not response.headers.get('Content-Type', '').startswith('text/csv'):
        raise ValueError(f"{url} did not return a CSV file")
    with open(csv_file_name, 'wb') as file:
        file.write(response.content)


def download_rows(url, turtle_file_name):
    """Save the sheet as CSV next to the Turtle file and return its rows as dictionaries."""
    csv_file = turtle_file_name.rsplit('.', 1)[0] + '.csv'
    download_csv(url, csv_file)
    with open(csv_file, encoding='utf-8', newline='') as file:
        return list(csv.DictReader(file))


def add_hierarchy(g, rows, id_column, number_property):
    """Number the nodes and link them by skos:broader / skos:narrower.

    The number (1, 4, 3, 0) has the parent (1, 4, 0, 0); a parent need not precede its
    children. Nothing is added for a sheet without the columns L1, L2, ...
    """
    levels = [c for c in (rows[0] if rows else []) if c and LEVEL_COLUMN.fullmatch(c)]
    if not levels:
        return
    numbered = {}
    for row in rows:
        label = row[id_column].strip()
        number = tuple(int(row[c] or 0) for c in levels)
        if number in numbered:
            print(f"WARNING: {label} and {numbered[number]} have the same number {number}")
        numbered.setdefault(number, label)
        g.add((ELIOZO[label], ELIOZO[number_property], Literal('.'.join(map(str, number)))))
        for level, value in zip(levels, number):
            g.add((ELIOZO[label], ELIOZO[f'sorter_{level}'], Literal(value, datatype=XSD.integer)))

    for number, label in numbered.items():
        depth = max((i for i, value in enumerate(number) if value), default=0)
        if depth == 0:
            continue
        parent = numbered.get(number[:depth] + (0,) * (len(number) - depth))
        if parent is None:
            print(f"WARNING: {label} {number} has no parent row")
            continue
        g.add((ELIOZO[label], SKOS.broader, ELIOZO[parent]))
        g.add((ELIOZO[parent], SKOS.narrower, ELIOZO[label]))
