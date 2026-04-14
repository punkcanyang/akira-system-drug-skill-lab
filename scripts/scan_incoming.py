#!/usr/bin/env python3
import argparse
from pathlib import Path
from collections import Counter
from _lab_utils import parse_alias_entries, detect_standard_name_from_filename, json_dump, DEFAULT_INCOMING, DEFAULT_ALIASES

ap = argparse.ArgumentParser(description='Scan DrugReport incoming directory and guess standard drug names from filenames.')
ap.add_argument('--incoming', default=DEFAULT_INCOMING)
ap.add_argument('--aliases', default=DEFAULT_ALIASES)
ap.add_argument('--include-hidden', action='store_true')
ap.add_argument('--format', choices=['json', 'summary'], default='json')
args = ap.parse_args()

entries = parse_alias_entries(args.aliases)
path = Path(args.incoming)
results = []
if path.exists():
    for p in sorted(path.iterdir()):
        if p.is_dir():
            continue
        if not args.include_hidden and p.name.startswith('.'):
            continue
        r = detect_standard_name_from_filename(p.name, entries)
        r['path'] = str(p)
        results.append(r)

if args.format == 'json':
    print(json_dump({'incoming': str(path), 'count': len(results), 'files': results}))
else:
    counts = Counter((x.get('standard_name') if x.get('status') == 'resolved' else x.get('status','unknown').upper()) for x in results)
    print(f'incoming	{path}')
    print(f'count	{len(results)}')
    for key in sorted(counts):
        print(f'{key}	{counts[key]}')
