#!/usr/bin/env python3
import argparse
from collections import defaultdict
from pathlib import Path
from _lab_utils import parse_alias_entries, parse_registry, detect_standard_name_from_filename, DEFAULT_INCOMING, DEFAULT_ALIASES, DEFAULT_REGISTRY, DEFAULT_HERMES

DEFAULT_VAULT_STATUS = str(Path(DEFAULT_HERMES) / 'obsidian' / 'Hermes Vault' / 'DrugReport' / 'Intake Status.md')

ap = argparse.ArgumentParser(description='Generate DrugReport intake status markdown.')
ap.add_argument('--incoming', default=DEFAULT_INCOMING)
ap.add_argument('--aliases', default=DEFAULT_ALIASES)
ap.add_argument('--registry', default=DEFAULT_REGISTRY)
ap.add_argument('--output', help='Optional markdown output path')
ap.add_argument('--write-vault-default', action='store_true', help='Write to the default Obsidian vault Intake Status.md')
ap.add_argument('--include-unresolved-section', action='store_true', default=True)
args = ap.parse_args()

entries = parse_alias_entries(args.aliases)
registry = {x['standard_name']: x for x in parse_registry(args.registry) if x.get('status') != 'example'}
groups = defaultdict(list)
incoming = Path(args.incoming)
for p in sorted(incoming.iterdir()) if incoming.exists() else []:
    if p.is_dir() or p.name.startswith('.'):
        continue
    res = detect_standard_name_from_filename(p.name, entries)
    key = res.get('standard_name') if res.get('status') == 'resolved' else 'UNRESOLVED'
    groups[key].append((p.name, res))

lines = ['# DrugReport / Intake Status', '', f'扫描目录：`{incoming}`', '']
total = sum(len(v) for v in groups.values())
lines += ['## 总览', f'- 文件总数：{total}']
for drug in sorted(groups):
    if drug == 'UNRESOLVED' and not args.include_unresolved_section:
        continue
    lines.append(f'- {drug}: {len(groups[drug])} 篇')
lines.append('')
for drug in sorted(groups):
    if drug == 'UNRESOLVED' and not args.include_unresolved_section:
        continue
    lines.append(f'## {drug}')
    if drug == 'UNRESOLVED':
        lines.append('- 状态：未归一 / 待人工确认')
    elif drug in registry:
        lines.append(f"- 状态：已有 skill，可走 existing-skill-update ({registry[drug].get('skill_name')})")
    else:
        lines.append('- 状态：未建 skill，优先走 new-drug-intake 或 local-report-ingestion')
    for name, res in groups[drug]:
        if res.get('status') == 'ambiguous':
            matches = ', '.join(x['standard_name'] for x in res.get('matches', []))
            lines.append(f'- {name}  [ambiguous: {matches}]')
        else:
            lines.append(f'- {name}')
    lines.append('')

content = chr(10).join(lines)
out_path = None
if args.write_vault_default:
    out_path = DEFAULT_VAULT_STATUS
elif args.output:
    out_path = args.output
if out_path:
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(content, encoding='utf-8')
print(content)
if out_path:
    print()
    print(f'[written] {out_path}')
