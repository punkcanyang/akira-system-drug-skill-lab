#!/usr/bin/env python3
import argparse, sys
from pathlib import Path
from _lab_utils import parse_registry, DEFAULT_REGISTRY, DEFAULT_SKILLS_ROOT, json_dump

REQUIRED_SECTION_SNIPPETS = [
    '基本信息',
    '药理 / 递质 / 网络作用',
    '偏移系统',
    '时间阶段',
    '风险与边界',
    'references / data 入口',
]

ap = argparse.ArgumentParser(description='Validate downstream AKIRA single-drug skill skeletons.')
ap.add_argument('--registry', default=DEFAULT_REGISTRY)
ap.add_argument('--skills-root', default=DEFAULT_SKILLS_ROOT)
ap.add_argument('--skill-name', help='Optional single skill name to validate')
ap.add_argument('--fail-on-issues', action='store_true')
args = ap.parse_args()

reg = parse_registry(args.registry)
results = []
for e in reg:
    if e.get('status') == 'example':
        continue
    if args.skill_name and e.get('skill_name') != args.skill_name:
        continue
    skill_rel = e.get('skill_path')
    full = Path(args.skills_root) / skill_rel
    item = {'standard_name': e['standard_name'], 'skill_name': e.get('skill_name'), 'path': str(full), 'issues': []}
    if not full.exists():
        item['issues'].append('missing_SKILL_md')
        item['status'] = 'fail'
        results.append(item)
        continue
    text = full.read_text(encoding='utf-8')
    root = full.parent
    if not (root / 'references').exists():
        item['issues'].append('missing_references_dir')
    if not (root / 'data').exists():
        item['issues'].append('missing_data_dir')
    for snippet in REQUIRED_SECTION_SNIPPETS:
        if snippet not in text:
            item['issues'].append(f'missing_section:{snippet}')
    if 'AKIRA-System-Core' not in text:
        item['issues'].append('missing_core_mount_reference')
    if 'reality return' not in text.lower() and '现实回收' not in text:
        item['issues'].append('missing_reality_return_reference')
    item['status'] = 'pass' if not item['issues'] else 'fail'
    results.append(item)

print(json_dump({'checked': len(results), 'results': results}))
if args.fail_on_issues and any(r['issues'] for r in results):
    sys.exit(1)
