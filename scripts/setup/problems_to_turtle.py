"""Download problem Markdown files listed in a YAML config and convert them to Turtle.

Usage:
    python problems_to_turtle.py [--config rdf_problems.yaml] [--output rdf_problems]

The defaults are relative to this script's directory; paths given on the
command line are relative to the current working directory.
See rdf_problems.yaml for the config format.
"""
import argparse
import csv
import glob
import os
import re
import sys

import yaml

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(current_dir, '../..'))
sys.path.insert(0, project_root)

from scripts.eliozo_client import EliozoClient

DEFAULT_CONFIG = os.path.join(current_dir, 'rdf_problems.yaml')
DEFAULT_OUTPUT = os.path.join(current_dir, 'rdf_problems')

CSV_HEADER = ['Repo', 'Source URL', 'ContentFile', 'Migration type',
              'Olimpiādes/krājumi', 'Publish']


def parse_years(spec):
    """Accept 2022, "1974-2026" or a list of years/ranges; return sorted ints."""
    items = spec if isinstance(spec, list) else [spec]
    years = set()
    for item in items:
        m = re.fullmatch(r'\s*(\d{4})\s*(?:-\s*(\d{4})\s*)?', str(item))
        if not m:
            raise ValueError(f'Invalid year specification: {item!r}')
        start = int(m.group(1))
        end = int(m.group(2) or start)
        if end < start:
            raise ValueError(f'Year range runs backwards: {item!r}')
        years.update(range(start, end + 1))
    return sorted(years)


def collection_items(name, coll):
    """Return a list of (key, dir_name) for a collection."""
    if 'dirs' in coll:
        return [(str(d), str(d)) for d in coll['dirs']]
    if 'years' not in coll:
        raise ValueError(f'Collection {name} needs either "dirs" or "years"')
    pattern = coll.get('pattern', name.lower().replace('.', '-') + '-{year}')
    skip = {int(y) for y in coll.get('skip', [])}
    split = {int(y): [str(s) for s in parts] for y, parts in (coll.get('split') or {}).items()}
    items = []
    for year in parse_years(coll['years']):
        if year in skip:
            continue
        for suffix in split.get(year, ['']):
            key = f'{year}{suffix}'
            items.append((key, pattern.format(year=key)))
    return items


def expand_config(config):
    """Expand the YAML config into rows matching the old spreadsheet columns."""
    defaults = config.get('defaults') or {}
    rows = []
    for name, coll in (config.get('collections') or {}).items():
        coll = coll or {}
        repo = coll.get('repo', defaults.get('repo', '')).rstrip('/')
        if repo.endswith('.git'):
            repo = repo[:-4]
        branch = coll.get('branch', defaults.get('branch', 'master'))
        path = coll.get('path', f"{defaults.get('base_path', '').strip('/')}/{name}").strip('/')
        coll_publish = coll.get('publish', True)
        overrides = {str(k): v or {} for k, v in (coll.get('overrides') or {}).items()}

        for key, dir_name in collection_items(name, coll):
            opts = {'master': coll.get('master', defaults.get('master', 'lv')),
                    'markdown': coll.get('markdown', []),
                    'publish': coll_publish}
            opts.update(overrides.get(dir_name, {}))
            opts.update(overrides.get(key, {}))

            source_url = f'{repo}/tree/{branch}/{path}/{dir_name}'
            publish = 'Yes' if opts['publish'] else 'No'
            files = [(opts['master'], 'Master')] + [(lang, 'Markdown') for lang in opts['markdown']]
            for lang, migration in files:
                rows.append([repo + '.git', source_url, f'content_{lang}', migration, dir_name, publish])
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
