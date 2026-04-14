#!/usr/bin/env python3
"""Drug Skill Lab structural eval — static checks only."""
import os, re, json
from pathlib import Path

LAB = os.path.expanduser("~/.hermes/skills/autonomous-ai-agents/akira-system-drug-skill-lab")
SKILLS_ROOT = os.path.expanduser("~/.hermes/skills/autonomous-ai-agents")

with open(os.path.join(LAB, "SKILL.md")) as f:
    skill = f.read()

with open(os.path.join(LAB, "README.md")) as f:
    readme = f.read()

def check_any(content, keywords, match="any"):
    """Return count of keywords found in content."""
    found = sum(1 for k in keywords if k.lower() in content.lower())
    if match == "any":
        return found > 0
    return found >= match

def file_exists(rel):
    return os.path.isfile(os.path.join(LAB, rel))

def dir_exists(rel):
    return os.path.isdir(os.path.join(LAB, rel))

# ── Dimension 1: structure_completeness ──
struct = {
    "SKILL.md": file_exists("SKILL.md"),
    "README.md": file_exists("README.md"),
    "references/": dir_exists("references"),
    "templates/": dir_exists("templates"),
    "data/": dir_exists("data"),
    "evals/": dir_exists("evals"),
    "scripts/": dir_exists("scripts"),
}
struct_score = round(sum(struct.values()) / len(struct) * 100, 1)

# ── Dimension 2: data_integrity ──
data_files = [
    "data/aliases.yaml",
    "data/skill-registry.yaml",
    "data/archive-index.yaml",
    "data/refusal-tracker.yaml",
    "data/field-schema.yaml",
    "data/evidence-levels.yaml",
]
data = {}
for f in data_files:
    data[f"exists_{Path(f).stem}"] = file_exists(f)
data_score = round(sum(data.values()) / len(data) * 100, 1)

# ── Dimension 3: entry_coverage ──
entries = {
    "new_drug_intake": check_any(skill, ["new-drug-intake"]),
    "existing_skill_update": check_any(skill, ["existing-skill-update"]),
    "local_report_ingestion": check_any(skill, ["local-report-ingestion"]),
    "alias_normalization": check_any(skill, ["alias-normalization"]),
    "skill_existence_decision": check_any(skill, ["skill-existence-decision"]),
    "registry_maintenance": check_any(skill, ["registry-maintenance"]),
    "research_intake": check_any(skill, ["research-intake"]),
}
entry_score = round(sum(entries.values()) / len(entries) * 100, 1)

# ── Dimension 4: pipeline_integrity ──
pipeline = {
    "intake_pipeline_ref": check_any(skill, ["intake-pipeline"]),
    "evidence_rubric_ref": check_any(skill, ["evidence-rubric"]),
    "field_mapping_ref": check_any(skill, ["field-mapping"]),
    "archive_tagging_ref": check_any(skill, ["archive-and-tagging"]),
    "skill_existence_policy_ref": check_any(skill, ["skill-existence-policy"]),
    "residue_aftereffects_ref": check_any(skill, ["residue-and-aftereffects"]),
    "testing_evals_ref": check_any(skill, ["testing-and-evals"]),
    "research_intake_bridge_ref": check_any(skill, ["research-intake-bridge"]),
    "integrate_hold_archive": check_any(skill, ["integrate", "hold", "archive"], 3),
    "evidence_levels": check_any(skill, ["证据等级"]),
}
pipeline_score = round(sum(pipeline.values()) / len(pipeline) * 100, 1)

# ── Dimension 5: alias_system ──
alias = {
    "aliases_yaml_exists": file_exists("data/aliases.yaml"),
    "aliases_yaml_has_content": os.path.getsize(os.path.join(LAB, "data/aliases.yaml")) > 200 if file_exists("data/aliases.yaml") else False,
    "normalize_aliases_script": file_exists("scripts/normalize_aliases.py"),
    "normalize_aliases_doc": file_exists("scripts/normalize-aliases.md"),
    "alias_normalization_entry": check_any(skill, ["alias-normalization"]),
    "standard_name_concept": check_any(skill, ["标准名"]),
    "ambiguous_handling": check_any(skill, ["歧义", "模糊"], "any"),
}
alias_score = round(sum(alias.values()) / len(alias) * 100, 1)

# ── Dimension 6: registry_health ──
registry = {
    "registry_yaml_exists": file_exists("data/skill-registry.yaml"),
    "registry_yaml_has_content": os.path.getsize(os.path.join(LAB, "data/skill-registry.yaml")) > 200 if file_exists("data/skill-registry.yaml") else False,
    "validate_registry_script": file_exists("scripts/validate_registry_consistency.py"),
    "validate_registry_doc": file_exists("scripts/validate-registry-consistency.md"),
    "validate_skeleton_script": file_exists("scripts/validate_downstream_skill_skeleton.py"),
    "validate_skeleton_doc": file_exists("scripts/validate-downstream-skill-skeleton.md"),
    "registry_maintenance_entry": check_any(skill, ["registry-maintenance"]),
    "alias_registry_sync_rule": check_any(skill, ["alias_without_registry_entry"]),
    "no_dangling_skill_path": check_any(skill, ["missing_skill_path"]),
}
registry_score = round(sum(registry.values()) / len(registry) * 100, 1)

# ── Dimension 7: eval_infrastructure ──
evals = {
    "evals_dir_exists": dir_exists("evals"),
    "evals_readme": file_exists("evals/README.md"),
    "lab_aliases_eval": file_exists("evals/lab/aliases.json"),
    "lab_intake_eval": file_exists("evals/lab/intake-status.json"),
    "lab_registry_eval": file_exists("evals/lab/registry-consistency.json"),
    "lab_skeleton_eval": file_exists("evals/lab/downstream-skeleton.json"),
    "ingestion_amphetamine_eval": file_exists("evals/ingestion/amphetamine-report-before-after.json"),
    "ingestion_datura_eval": file_exists("evals/ingestion/datura-report-before-after.json"),
    "drug_eval_runner": file_exists("scripts/run_drug_skill_evals.py"),
    "amphetamine_evals_json": os.path.isfile(os.path.join(SKILLS_ROOT, "akira-amphetamine/evals/evals.json")),
    "datura_evals_json": os.path.isfile(os.path.join(SKILLS_ROOT, "akira-datura/evals/evals.json")),
    "lsd_evals_json": os.path.isfile(os.path.join(SKILLS_ROOT, "akira-lsd/evals/evals.json")),
}
evals_score = round(sum(evals.values()) / len(evals) * 100, 1)

# ── Dimension 8: template_coverage ──
tmpl = {
    "drug_skill_template": file_exists("templates/drug-skill-template.md"),
    "pharmacology_template": file_exists("templates/pharmacology-template.md"),
    "subjective_pattern_template": file_exists("templates/subjective-pattern-template.md"),
    "dimension_shift_template": file_exists("templates/dimension-shift-template.md"),
    "risk_boundary_template": file_exists("templates/risk-boundary-template.md"),
}
tmpl_score = round(sum(tmpl.values()) / len(tmpl) * 100, 1)

# ── Dimension 9: script_tooling ──
scripts = {
    "normalize_aliases": file_exists("scripts/normalize_aliases.py"),
    "scan_incoming": file_exists("scripts/scan_incoming.py"),
    "generate_intake_status": file_exists("scripts/generate_intake_status.py"),
    "validate_registry": file_exists("scripts/validate_registry_consistency.py"),
    "validate_skeleton": file_exists("scripts/validate_downstream_skill_skeleton.py"),
    "run_drug_skill_evals": file_exists("scripts/run_drug_skill_evals.py"),
    "lab_utils": file_exists("scripts/_lab_utils.py"),
    "scan_incoming_doc": file_exists("scripts/scan-incoming.md"),
    "generate_intake_doc": file_exists("scripts/generate-intake-status.md"),
}
scripts_score = round(sum(scripts.values()) / len(scripts) * 100, 1)

# ── Dimension 10: composability ──
compos = {
    "refs_akira_core": check_any(skill, ["AKIRA-System-Core"]),
    "refs_akira_eva": check_any(skill, ["akira-system-eva"]),
    "refs_drug_skills": check_any(skill, ["AKIRA-LSD", "akira-lsd", "akira-amphetamine", "akira-datura"], 2),
    "refs_templates": check_any(skill, ["drug-skill-template", "pharmacology-template", "risk-boundary-template"], 2),
    "refs_scripts": check_any(skill, ["normalize_aliases.py", "scan_incoming.py", "run_drug_skill_evals.py"], 2),
    "has_install": check_any(readme, ["安装", "Install"]),
    "has_cross_agent": check_any(readme, ["跨 Agent", "适配", "跨 agent"]),
    "readme_size_ok": len(readme) > 1500,
    "skill_frontmatter": skill.strip().startswith("---"),
    "has_decision_flow": check_any(skill, ["决策流"]),
    "has_output_contract": check_any(skill, ["产出契约"]),
    "has_constraints": check_any(skill, ["强制约束"]),
}
compos_score = round(sum(compos.values()) / len(compos) * 100, 1)

# ── Weights ──
weights = {
    "structure_completeness": 0.10,
    "data_integrity": 0.10,
    "entry_coverage": 0.12,
    "pipeline_integrity": 0.12,
    "alias_system": 0.10,
    "registry_health": 0.12,
    "eval_infrastructure": 0.12,
    "template_coverage": 0.08,
    "script_tooling": 0.10,
    "composability": 0.04,
}

scores = {
    "structure_completeness": struct_score,
    "data_integrity": data_score,
    "entry_coverage": entry_score,
    "pipeline_integrity": pipeline_score,
    "alias_system": alias_score,
    "registry_health": registry_score,
    "eval_infrastructure": evals_score,
    "template_coverage": tmpl_score,
    "script_tooling": scripts_score,
    "composability": compos_score,
}

total = round(sum(scores[k] * weights[k] for k in scores), 1)
weakest_dim = min(scores, key=scores.get)

print("=== AKIRA-Drug-Skill-Lab Eval ===\n")
for dim, sc in sorted(scores.items(), key=lambda x: x[1]):
    marker = " ← weakest" if dim == weakest_dim else ""
    print(f"  {dim:30s}  {sc:5.1f}{marker}")
print(f"\n  {'total_score':30s}  {total:5.1f}")
print(f"  {'weakest':30s}  {weakest_dim}")

# Detail: weakest dimension breakdowns
print(f"\n=== {weakest_dim} breakdown ===")
eval_map = {
    "structure_completeness": struct,
    "data_integrity": data,
    "entry_coverage": entries,
    "pipeline_integrity": pipeline,
    "alias_system": alias,
    "registry_health": registry,
    "eval_infrastructure": evals,
    "template_coverage": tmpl,
    "script_tooling": scripts,
    "composability": compos,
}
for k, v in eval_map[weakest_dim].items():
    print(f"  {'✅' if v else '❌'} {k}")

# All failed checks
print("\n=== All failed checks ===")
any_failed = False
for dim_name, checks in eval_map.items():
    for k, v in checks.items():
        if not v:
            print(f"  [{dim_name}] ❌ {k}")
            any_failed = True
if not any_failed:
    print("  (none)")
