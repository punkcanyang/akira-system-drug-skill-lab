#!/usr/bin/env python3
import os, re, json
from pathlib import Path

HOME = str(Path.home())
DEFAULT_HERMES = os.path.join(HOME, '.hermes')
DEFAULT_SKILLS_ROOT = os.path.join(DEFAULT_HERMES, 'skills')
DEFAULT_LAB_ROOT = os.path.join(DEFAULT_SKILLS_ROOT, 'autonomous-ai-agents', 'akira-system-drug-skill-lab')
DEFAULT_ALIASES = os.path.join(DEFAULT_LAB_ROOT, 'data', 'aliases.yaml')
DEFAULT_REGISTRY = os.path.join(DEFAULT_LAB_ROOT, 'data', 'skill-registry.yaml')
DEFAULT_ARCHIVE = os.path.join(DEFAULT_LAB_ROOT, 'data', 'archive-index.yaml')
DEFAULT_REFUSAL = os.path.join(DEFAULT_LAB_ROOT, 'data', 'refusal-tracker.yaml')
DEFAULT_INCOMING = os.path.join(DEFAULT_HERMES, 'obsidian', 'Hermes Vault', 'DrugReport', 'incoming')


def read_text(path):
    return Path(path).read_text(encoding='utf-8')


def normalize_token(s: str) -> str:
    s = s.strip().lower()
    s = s.replace('_', ' ').replace('-', ' ')
    s = re.sub(r'\s+', ' ', s)
    return s


def normalize_filename_for_match(name: str) -> str:
    stem = Path(name).stem.lower()
    stem = stem.replace('_', ' ').replace('-', ' ')
    stem = re.sub(r'[：:，,（）()\[\]{}]+', ' ', stem)
    stem = re.sub(r'\s+', ' ', stem).strip()
    return stem


def parse_simple_list_after(lines, start_idx, parent_indent):
    out = []
    i = start_idx + 1
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        indent = len(line) - len(line.lstrip(' '))
        if indent <= parent_indent:
            break
        m = re.match(r'^\s*-\s+(.*)$', line)
        if m:
            out.append(m.group(1).strip())
        i += 1
    return out, i


def parse_alias_entries(path=DEFAULT_ALIASES):
    lines = read_text(path).splitlines()
    entries = []
    current = None
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r'^\s*-\s+standard_name:\s*(.+)$', line)
        if m:
            if current:
                entries.append(current)
            current = {
                'standard_name': m.group(1).strip(),
                'aliases': [], 'slang': [], 'common_misspellings': [], 'variants': [],
                'common_false_matches': [], 'ambiguous_terms': [], 'needs_manual_confirmation': False,
                'status': 'active',
            }
            i += 1
            continue
        if current:
            m = re.match(r'^\s{6}(aliases|slang|common_misspellings|variants|common_false_matches):\s*(.*)$', line)
            if m:
                key = m.group(1)
                value = m.group(2).strip()
                if value == '[]':
                    current[key] = []
                    i += 1
                    continue
                lst, ni = parse_simple_list_after(lines, i, 6)
                current[key] = lst
                i = ni
                continue
            m = re.match(r'^\s{6}needs_manual_confirmation:\s*(true|false)$', line)
            if m:
                current['needs_manual_confirmation'] = (m.group(1) == 'true')
            m = re.match(r'^\s{6}status:\s*(.+)$', line)
            if m:
                current['status'] = m.group(1).strip()
            if re.match(r'^\s{6}ambiguous_terms:\s*\[\]\s*$', line):
                current['ambiguous_terms'] = []
            elif re.match(r'^\s{6}ambiguous_terms:\s*$', line):
                terms = []
                j = i + 1
                while j < len(lines):
                    l2 = lines[j]
                    if not l2.strip():
                        j += 1
                        continue
                    indent2 = len(l2) - len(l2.lstrip(' '))
                    if indent2 <= 6:
                        break
                    mm = re.match(r'^\s*-\s+term:\s*(.+)$', l2)
                    if mm:
                        terms.append(mm.group(1).strip())
                    j += 1
                current['ambiguous_terms'] = terms
                i = j
                continue
        i += 1
    if current:
        entries.append(current)
    return entries


def build_alias_index(entries):
    idx = {}
    ambiguous = set()
    for e in entries:
        std = e['standard_name']
        terms = [std] + e.get('aliases', []) + e.get('slang', []) + e.get('common_misspellings', []) + e.get('variants', [])
        for t in terms:
            if not t:
                continue
            n = normalize_token(t)
            idx.setdefault(n, set()).add(std)
        for t in e.get('ambiguous_terms', []):
            ambiguous.add(normalize_token(t))
    return idx, ambiguous


def resolve_term(term, entries=None):
    entries = entries or parse_alias_entries()
    idx, ambiguous = build_alias_index(entries)
    n = normalize_token(term)
    hits = sorted(idx.get(n, []))
    if n in ambiguous:
        return {'query': term, 'normalized': n, 'status': 'ambiguous', 'matches': hits}
    if len(hits) == 1:
        return {'query': term, 'normalized': n, 'status': 'resolved', 'standard_name': hits[0], 'matches': hits}
    if len(hits) > 1:
        return {'query': term, 'normalized': n, 'status': 'ambiguous', 'matches': hits}
    return {'query': term, 'normalized': n, 'status': 'unresolved', 'matches': []}


def detect_standard_name_from_filename(name, entries=None):
    entries = entries or parse_alias_entries()
    idx, ambiguous = build_alias_index(entries)
    source = normalize_filename_for_match(name)
    found = []
    for token, stds in idx.items():
        if not token or token in ambiguous:
            continue
        if token in source:
            for s in stds:
                found.append((token, s))
    found.sort(key=lambda x: (-len(x[0]), x[1]))
    unique = []
    seen = set()
    for token, std in found:
        if std not in seen:
            unique.append({'matched_token': token, 'standard_name': std})
            seen.add(std)
    if not unique:
        return {'file': name, 'status': 'unresolved', 'matches': []}
    if len(unique) == 1:
        return {'file': name, 'status': 'resolved', **unique[0], 'matches': unique}
    return {'file': name, 'status': 'ambiguous', 'matches': unique}


def parse_registry(path=DEFAULT_REGISTRY):
    lines = read_text(path).splitlines()
    items = []
    current = None
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r'^\s*-\s+standard_name:\s*(.+)$', line)
        if m:
            if current:
                items.append(current)
            current = {'standard_name': m.group(1).strip()}
            i += 1
            continue
        if current:
            for key in ['skill_name', 'skill_path', 'status', 'category', 'notes', 'created_at', 'updated_at']:
                m2 = re.match(r'^\s{6}' + re.escape(key) + r':\s*(.+)$', line)
                if m2:
                    current[key] = m2.group(1).strip()
            m3 = re.match(r'^\s{6}aliases:\s*(.*)$', line)
            if m3:
                if m3.group(1).strip() == '[]':
                    current['aliases'] = []
                else:
                    current['aliases'], i = parse_simple_list_after(lines, i, 6)
                    continue
        i += 1
    if current:
        items.append(current)
    return items


def parse_archive_entries(path=DEFAULT_ARCHIVE):
    lines = read_text(path).splitlines()
    items = []
    current = None
    for line in lines:
        m = re.match(r'^\s*-\s+archive_id:\s*(.+)$', line)
        if m:
            if current:
                items.append(current)
            current = {'archive_id': m.group(1).strip()}
            continue
        if current:
            for key in ['drug_name', 'status', 'related_skill', 'source_ref']:
                m2 = re.match(r'^\s{6}' + re.escape(key) + r':\s*(.+)$', line)
                if m2:
                    current[key] = m2.group(1).strip()
    if current:
        items.append(current)
    return items


def json_dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)
