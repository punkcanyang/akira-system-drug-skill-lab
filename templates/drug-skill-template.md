---
name: AKIRA-{{DrugName}}
description: {{DrugName}} 的单药物偏移 skill，基于 AKIRA-System-Core 的共享坐标轴与回收框架，描述其药理作用、状态偏移、时间阶段、维度进入与风险边界。
version: 0.1.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags:
      - akira
      - single-drug-skill
      - {{DrugName}}
      - cognitive-shift
      - state-modulation
---

# AKIRA-{{DrugName}}

当任务明确涉及 {{DrugName}} 的药理作用、主观效应、认知/价值/社会/行为偏移、时间阶段、维度进入、回返与残留、或相关风险边界时，使用本 skill。

本 skill 必须挂载在 AKIRA-System-Core 上理解，不能脱离 Core 单独解释成人格替代系统。

## 1. 基本信息
- standard_name: {{DrugName}}
- aliases: []
- category: {{Category}}
- routes: []
- duration_overview:
  - onset:
  - rise:
  - peak:
  - comedown:
  - after_effect:

## 2. 药理 / 递质 / 网络作用
- receptor_actions: []
- transporter_actions: []
- metabolism: []
- interaction_notes: []
- core_mechanisms: []
- mechanism_uncertainty:
- neurotransmitter_directions:
  dopamine:
  serotonin:
  norepinephrine:
  GABA:
  glutamate:
  acetylcholine:
- network_effects:
  DMN:
  ECN:
  SN:
  reward_motivation:
  threat_monitoring:
  sensory_gating:
  memory_integration:
  social_cognition:

## 3. 偏移系统
### 3.1 cognitive_shift
- attention:
- association_style:
- abstraction_level:
- temporal_experience:
- reality_attachment:
- language_texture:
- memory_pattern:

### 3.2 value_shift
- salience_reordering:
- meaning_intensity:
- safety_weight:
- long_term_weighting:
- boundary_mobility:

### 3.3 social_shift
- social_drive:
- trust_bias:
- threat_reading:
- closeness_tendency:
- interpersonal_boundary:

### 3.4 behavioral_shift
- impulsivity:
- exploratory_drive:
- repetitive_patterning:
- behavioral_coherence:
- risk_behavior_tendency:

### 3.5 dimension_shift
- norm_loosening:
- connection_proliferation:
- perspective_unbinding:
- concept_generation:
- overmeaning_risk:
- reintegration_capacity:
- entry_depth_tendency:
- reorganization_intensity:
- symbolic_density:
- reassembly_difficulty:

## 4. 时间阶段
- pre_onset:
- onset_rise:
- peak:
- comedown:
- after_effect:
- residue:

## 5. 维度进入与现实回收
- reality_return_resistance:
- reality_return_triggers:
- return_process:
  speed:
  stability:
  continuity:
  reality_attachment_after_return:
- residue_domains:
  cognitive:
  emotional:
  value_ordering:
  social_relationship:
  body_rhythm:

## 6. 风险与边界
- acute:
- chronic:
- interaction:
- dependency:
- acute_behavioral_risk:
- reality_detachment_risk:
- social_consequence_risk:
- misinterpretation_risk:

## 7. 证据状态
- strongest_sources: []
- conflicts: []
- open_questions: []

## 8. references / data 入口
### references
- basic-info.md
- pharmacology.md
- subjective-patterns.md
- risks-and-boundaries.md
- update-log.md

### data
- profile.yaml
- aliases.yaml
- phase-model.yaml
- evidence-map.yaml
