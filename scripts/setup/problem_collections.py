"""Expand rdf_problems.yaml into the list of problem directories to publish.

This module is the single reader of rdf_problems.yaml. It is used by
problems_to_turtle.py (this repository) and by eliozo_dao.import_problems
(qualification-project), which converts the same directories to Turtle and
copies their images. It needs only PyYAML.

    from problem_collections import load_problem_dirs
    for d in load_problem_dirs("rdf_problems.yaml"):
        print(d.repo, d.branch, d.rel_path, d.master, d.markdown, d.publish)

See rdf_problems.yaml for the config format.
"""
import os
import re
from dataclasses import dataclass, field

import yaml

DEFAULT_CONFIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rdf_problems.yaml')


@dataclass(frozen=True)
class ProblemDir:
    collection: str          # e.g. LV.TST
    repo: str                # GitHub URL without ".git"
    branch: str
    path: str                # folder in the repo that holds the directories, e.g. problembase/LV.TST
    dir_name: str            # e.g. lv-tst-2015
    master: str              # language of the master file (its <small> metadata is imported)
    markdown: tuple = field(default_factory=tuple)   # extra languages imported as texts only
    publish: bool = True

    @property
    def rel_path(self):
        """Path of the directory inside the repository."""
        return f'{self.path}/{self.dir_name}'

    @property
    def languages(self):
        """[(lang, is_master)] of the content files to import."""
        return [(self.master, True)] + [(lang, False) for lang in self.markdown]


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
    """The parsed YAML -> [ProblemDir] in the order of the file (unpublished ones included)."""
    defaults = config.get('defaults') or {}
    result = []
    for name, coll in (config.get('collections') or {}).items():
        coll = coll or {}
        repo = coll.get('repo', defaults.get('repo', '')).rstrip('/')
        if repo.endswith('.git'):
            repo = repo[:-4]
        branch = coll.get('branch', defaults.get('branch', 'master'))
        path = coll.get('path', f"{defaults.get('base_path', '').strip('/')}/{name}").strip('/')
        overrides = {str(k): v or {} for k, v in (coll.get('overrides') or {}).items()}

        for key, dir_name in collection_items(name, coll):
            opts = {'master': coll.get('master', defaults.get('master', 'lv')),
                    'markdown': coll.get('markdown', []),
                    'publish': coll.get('publish', True)}
            opts.update(overrides.get(dir_name, {}))
            opts.update(overrides.get(key, {}))
            result.append(ProblemDir(collection=name, repo=repo, branch=branch, path=path,
                                     dir_name=dir_name, master=str(opts['master']),
                                     markdown=tuple(str(x) for x in opts['markdown']),
                                     publish=bool(opts['publish'])))
    return result


def load_problem_dirs(config_path=DEFAULT_CONFIG, published_only=False):
    with open(config_path, encoding='utf-8') as f:
        dirs = expand_config(yaml.safe_load(f) or {})
    return [d for d in dirs if d.publish] if published_only else dirs
