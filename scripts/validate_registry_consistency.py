#!/usr/bin/env python3
import argparse, os, sys
from pathlib import Path
from _lab_utils import parse_alias_entries, parse_registry, parse_archive_entries, DEFAULT_ALIASES, DEFAULT_REGISTRY, DEFAULT_ARCHIVE, DEFAULT_SKILLS_ROOT, json_dump

ap = argparse.ArgumentParser(description='Validate consistency across aliases, registry, and archive index.')
ap.add_argument('--aliases', default=DEFAULT_ALIASES)
ap.add_argument('--registry', default=DEFAULT_REGISTRY)
ap.add_argument('--archive', default=DEFAULT_ARCHIVE)
ap.add_argument('--skills-root', default=DEFAULT_SKILLS_ROOT)
ap.add_argument('--fail-on-issues', action='store_true')
ap.add_argument('--ignore-type', action='append', default=[], help='Issue type to ignore; repeatable')
args = ap.parse_args()

alias_entries = [e for e in parse_alias_entries(args.aliases) if e.get('status') != 'example']
registry_entries = parse_registry(args.registry)
archive_entries = parse_archive_entries(args.archive)
ignore = set(args.ignore_type)

alias_names = {e['standard_name'] for e in alias_entries}
registry_names = {e['standard_name'] for e in registry_entries if e.get('status') != 'example'}
issues = []

def add(issue):
    if issue['type'] not in ignore:
        issues.append(issue)

for e in registry_entries:
    if e.get('status') == 'example':
        continue
    std = e['standard_name']
    if std not in alias_names:
        add({'type': 'registry_missing_alias_entry', 'standard_name': std})
    skill_path = e.get('skill_path')
    if skill_path:
        full = Path(args.skills_root) / skill_path
        if not full.exists():
            add({'type': 'missing_skill_path', 'standard_name': std, 'path': str(full)})

for std in sorted(alias_names - registry_names):
    add({'type': 'alias_without_registry_entry', 'standard_name': std})

known_skill_names = {e.get('skill_name') for e in registry_entries if e.get('skill_name')}
for a in archive_entries:
    rs = a.get('related_skill')
    if rs and rs not in known_skill_names:
        add({'type': 'archive_related_skill_unknown', 'archive_id': a.get('archive_id'), 'related_skill': rs})
    src = a.get('source_ref')
    if src and src.startswith('~'):
        src = os.path.expanduser(src)
    if src and not Path(src).exists():
        add({'type': 'archive_source_ref_missing', 'archive_id': a.get('archive_id'), 'source_ref': src})

print(json_dump({'issue_count': len(issues), 'issues': issues}))
if args.fail_on_issues and issues:
    sys.exit(1)
