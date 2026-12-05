"""Download problem Markdown files listed in a YAML config and convert them to Turtle.

Usage:
    python problems_to_turtle.py [--config rdf_problems.yaml] [--output rdf_problems]

The defaults are relative to this script's directory; paths given on the
command line are relative to the current working directory.
See rdf_problems.yaml for the config format; problem_collections.py expands it
(the same expansion is used by eliozo_dao.import_problems in qualification-project).
"""
import argparse
import csv
import glob
import os
import sys

import yaml

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(current_dir, '../..'))
sys.path.insert(0, project_root)

from scripts.eliozo_client import EliozoClient
sys.path.insert(0, current_dir)
import problem_collections  # noqa: E402  (the single reader of rdf_problems.yaml)

DEFAULT_CONFIG = os.path.join(current_dir, 'rdf_problems.yaml')
DEFAULT_OUTPUT = os.path.join(current_dir, 'rdf_problems')

CSV_HEADER = ['Repo', 'Source URL', 'ContentFile', 'Migration type',
              'Olimpiādes/krājumi', 'Publish']


def expand_config(config):
    """Expand the YAML config into rows matching the old spreadsheet columns."""
    rows = []
    for d in problem_collections.expand_config(config):
        source_url = f'{d.repo}/tree/{d.branch}/{d.rel_path}'
        publish = 'Yes' if d.publish else 'No'
        for lang, is_master in d.languages:
            rows.append([d.repo + '.git', source_url, f'content_{lang}',
                         'Master' if is_master else 'Markdown', d.dir_name, publish])
    return rows


def clean_output_dir(output_dir):
    """Remove earlier results without touching unrelated files."""
    os.makedirs(output_dir, exist_ok=True)
    for pattern in ('*.md', '*.ttl', 'spreadsheet.csv'):
        for f in glob.glob(os.path.join(output_dir, pattern)):
            os.remove(f)


def main():
    parser = argparse.ArgumentParser(description='Convert Markdown problem collections listed in a YAML file to Turtle.')
    parser.add_argument('--config', default=DEFAULT_CONFIG,
                        help='YAML file listing the problem collections (default: rdf_problems.yaml next to this script)')
    parser.add_argument('--output', default=DEFAULT_OUTPUT,
                        help='Directory for the .md and .ttl output (default: rdf_problems next to this script)')
    args = parser.parse_args()

    # Latvian column names and texts are printed; avoid cp1252 errors on Windows.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8', errors='replace')

    config_path = os.path.abspath(args.config)
    output_dir = os.path.abspath(args.output)

    with open(config_path, encoding='utf-8') as f:
        config = yaml.safe_load(f)
    rows = expand_config(config)
    published = sum(1 for r in rows if r[5] == 'Yes')
    print(f'{config_path}: {len(rows)} files, {published} to publish')

    clean_output_dir(output_dir)

    # The converter reads the same CSV layout as the old Google spreadsheet,
    # so the generated list is saved next to the output for reference.
    csv_file_path = os.path.join(output_dir, 'spreadsheet.csv')
    with open(csv_file_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(CSV_HEADER)
        writer.writerows(rows)

    client = EliozoClient('NA', 'NA', 'NA')
    reference_file = os.path.join(current_dir, 'problemdata.json')
    if os.path.exists(reference_file):
        os.remove(reference_file)
    client.set_reference(reference_file)

    print(f'Converting Markdown problems to Turtle in {output_dir} ...')
    client.md_repository_csv_to_turtle(output_dir, csv_file_path)
    print('Done.')


if __name__ == '__main__':
    main()
