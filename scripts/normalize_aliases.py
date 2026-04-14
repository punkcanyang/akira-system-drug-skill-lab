#!/usr/bin/env python3
import argparse
from _lab_utils import parse_alias_entries, resolve_term, json_dump, DEFAULT_ALIASES

ap = argparse.ArgumentParser(description='Normalize drug aliases to standard names for AKIRA-System-Drug-Skill-Lab.')
ap.add_argument('terms', nargs='+', help='Raw drug terms to normalize')
ap.add_argument('--aliases', default=DEFAULT_ALIASES)
ap.add_argument('--format', choices=['json', 'tsv'], default='json')
args = ap.parse_args()

entries = parse_alias_entries(args.aliases)
out = [resolve_term(term, entries) for term in args.terms]
if args.format == 'json':
    print(json_dump(out))
else:
    print('query	status	standard_name	matches')
    for row in out:
        print(f"{row.get('query','')}	{row.get('status','')}	{row.get('standard_name','')}	{','.join(row.get('matches', []))}")
