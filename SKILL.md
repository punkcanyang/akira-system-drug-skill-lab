---
name: AKIRA-System-Drug-Skill-Lab
description: AKIRA 系列的药物资料工厂，负责药物识别、资料 intake、证据等级、字段映射、资料分流、单药物 skill 创建与更新规则。
version: 0.2.1
last_updated: 2026-04-13
author: AKIRA & Punkcan
license: MIT
metadata:
  hermes:
    tags:
      - akira
      - drug-skill-lab
      - intake-system
      - evidence-mapping
      - cognitive-shift
---

# AKIRA-System-Drug-Skill-Lab

当任务涉及药物资料整理、药物识别归一、证据分级、字段映射、已有单药物 skill 更新、或本地 DrugReport 吸收时，使用本 skill。

## 1. 入口

标准入口固定为：
- `new-drug-intake`
- `existing-skill-update`
- `local-report-ingestion`
- `alias-normalization`
- `skill-existence-decision`
- `registry-maintenance`
- `research-intake`（文献调研入口）

### 1.1 new-drug-intake
适用：
- 新药物首次进入系统
- 还没有对应单药物 skill

最小动作：
- 识别标准名
- 走 intake pipeline
- 判断是否达到建 skill 门槛
- 更新 registry / aliases / refusal / archive

### 1.2 existing-skill-update
适用：
- 已有对应单药物 skill
- 需要把新资料整合进已有结构

最小动作：
- 读原 skill
- 走 intake pipeline
- 直接三分流 integrate / hold / archive
- 必要时更新 references / data / update-log

### 1.3 local-report-ingestion
适用：
- 资料来自 Obsidian `DrugReport/` 或 `DrugReport/incoming/`
- 材料是本地整理稿、二级综述、读书笔记、拼接报告

最小动作：
- 扫描 incoming
- 识别药物
- 生成 intake status
- 先登记 hold_reference
- 做 first-pass extraction
- 再转 source-level verification

新增经验规则：
- 如果用户明确指出“Obsidian 里已经有该药物文献”，不要先空搭单药物样板或 runtime 样板；先把本地文献吃进去。
- 先从本地报告抽 `药理机制 / 时间形态 / 风险边界 / 回返特征 / residue`，再反推单药物 skill 的 runtime 骨架。
- 对 Datura 这类高变异、高失现实风险对象，优先从文献抽时间形态（如 layered / false recovery / peeling），不要先套用 LSD 式单峰或 insight-forward 模型。
- 对 Amphetamine 这类具有明确制剂分支与给药途径分支的对象，不要先写单一 generic runtime 曲线；先把 `formulation`（如 immediate_release / extended_release / lisdexamfetamine）与 `route`（如 oral_clinical / intranasal_nonmedical / smoked_or_injected_nonmedical）拆开，再决定 runtime 轴。
- Amphetamine 类 runtime 的主轴不应照搬 Datura / LSD 的现实附着或象征密度框架；更稳的最小维度是 `focus_gain / task_capture / sympathetic_load / reward_pull / irritability_risk / psychotic_drift_risk`。
- 当 formulation/route 分支已经立住后，再继续加交互层，优先顺序是：`redose -> binge pattern -> sleep debt amplification`，不要一开始伪装成完整药代模型。
- 当一个新单药物 skill 已经从本地文献中抽出了稳定主框架，不要只停在 `SKILL.md + runtime`；应继续补成完整草体包：`evidence yaml -> human-readable references -> README -> 最小 evals/evals.json -> update-log`。
- 最小 eval 不求自动执行器先就位，但至少要覆盖：`框架路由是否正确`、`runtime 输入边界是否正确`、`最关键风险边界是否被抓住`。
- 只要某单药物 skill 新增了分支化 runtime，就应同步补一个单独的 `formulation-and-route-notes.md`（或等价名字）来解释为什么不能压成单一曲线，避免后续维护时被写扁。
- 对 stimulant / amphetamine 一类对象，先把 `therapeutic window` 和 `misuse window` 分开，再写单药物 skill；不要先套一个泛“兴奋剂”模板。
- 对存在明显剂型 / 途径分支的药物（如 IR / XR / prodrug / fast nonmedical routes），不要先急着写统一 runtime 曲线；先把 `formulation / route` 的结构分支立出来，再决定是否需要 runtime。

### 1.4 alias-normalization
适用：
- 黑话、缩写、模糊词、拼写变体需要归一

最小动作：
- 查 aliases
- 输出标准名 / 模糊状态 / 是否需人工确认
- 必要时补 aliases.yaml

### 1.5 skill-existence-decision
适用：
- 需要判断某药物该不该建 skill
- 或判断已有 skill 是否只更新不重建

最小动作：
- 查 registry
- 查 refusal tracker
- 判断是否已有 skill、是否应新建、是否应继续静默

### 1.6 registry-maintenance
适用：
- skill-registry、aliases、archive-index、refusal-tracker 等需要校验或整理

最小动作：
- 做一致性检查
- 修正 registry 与下游 skill 的偏差
- 确保引用路径、标准名、状态字段一致

新增经验规则：
- 只要 `data/aliases.yaml` 里把某药物条目标成 active，就要同步保证 registry 有对应 entry；否则 `validate_registry_consistency.py` 会报 `alias_without_registry_entry`。
- 如果 registry 已加了 skill_path，但下游 skill 还没正式写完，先补一个最小 draft stub，也不要留下悬空路径；否则会报 `missing_skill_path`。

### 1.7 research-intake
适用：
- 用户明确要求做药物文献调研
- 某药物证据等级不足，需要补充学术来源
- 现有 skill 中有待验证的引用条目
- 需要更新已有 skill 的证据基础

最小动作：
- 走迭代式文献搜索（breadth-then-depth，2-4 轮）
- 对每条引用执行强制 5 步核验（search → verify → retrieve → validate → add）
- 将核验通过的证据映射到 intake schema
- 按 integrate / hold / archive 分流回写

详细流程见 `references/research-intake-bridge.md`。

## 2. 决策流

主决策流固定为：
1. 确认入口类型
2. 标准名归一
3. 判断是否已有 skill
4. 走 intake pipeline
5. 输出 integrate / hold / archive 或 create / update / keep_silent
6. 回写 registry / archive / downstream skill

### 2.1 已有 skill
- 直接走：detect -> classify -> score evidence -> map to schema -> integrate / hold / archive
- 不先统一进候选池

### 2.2 本地报告
- 先 hold_reference
- 先抽字段，不直接写进核心 evidence
- 关键 DOI / 原始来源核验后，再决定 integrate
- 核验完成后，必须把本地报告从 hold_reference 改成：
  - `superseded`：已吸收进核心 evidence
  - `archived`：保留为边界 / 解释 / 历史层

### 2.3 未有 skill
- 先判断是否应创建
- 若不满足创建门槛，仍可先 archive / hold
- 若用户对该药物累计三次明确拒建，默认不再主动询问

## 3. 产出契约

本 skill 的产出必须是以下之一或组合：
- 标准名归一结果
- intake status
- integrate / hold / archive 决定
- 单药物 skill 创建或更新结果
- registry / aliases / archive / refusal 数据更新
- source verification 记录
- caution / boundaries 页

### 3.1 强制约束
- 不把短时药物状态写成人格本质
- 不把文学性表达直接写成药理结论
- 不把本地二级综述直接写进核心 evidence
- 不把 case report 直接写成治疗结论
- 不让本地报告长期卡在 hold_reference 不处理

## 4. 调用条件

### 4.1 应调用本 skill 的情况
- 用户提到具体药物并要求整理/吸收
- 用户投喂新的 DrugReport 文件
- 需要判断某药物是否已有 AKIRA skill
- 需要更新 aliases / registry / archive-index / refusal-tracker
- 需要把新资料整合进已有单药物 skill
- 用户要求做药物文献调研或补充学术证据（走 research-intake）

### 4.2 不应由本 skill 单独完成的情况
- 重写 AKIRA-System-Core 底盘
- 把药物 skill 写成人格替代包
- 把用户单次状态直接定义为稳定事实
- 覆盖 SOUL.md / USER.md 原结构

## 5. 主文件保留范围

主文件只保留：
- 入口
- 决策流
- 产出契约
- 调用条件

细则更多放进：
- `references/intake-pipeline.md`
- `references/evidence-rubric.md`
- `references/field-mapping.md`
- `references/archive-and-tagging.md`
- `references/skill-existence-policy.md`
- `references/residue-and-aftereffects.md`
- `references/testing-and-evals.md`

## 6. 运行时优先读取

### references
- `references/intake-pipeline.md`
- `references/evidence-rubric.md`
- `references/field-mapping.md`
- `references/archive-and-tagging.md`
- `references/skill-existence-policy.md`
- `references/residue-and-aftereffects.md`
- `references/testing-and-evals.md`
- `references/research-intake-bridge.md`：文献调研流程（迭代搜索 + 引用核验 + 证据提取）

### data
- `data/skill-registry.yaml`
- `data/archive-index.yaml`
- `data/aliases.yaml`
- `data/field-schema.yaml`
- `data/evidence-levels.yaml`
- `data/refusal-tracker.yaml`

### templates
- `templates/drug-skill-template.md`
- `templates/pharmacology-template.md`
- `templates/subjective-pattern-template.md`
- `templates/dimension-shift-template.md`
- `templates/risk-boundary-template.md`

### scripts
### scripts / tools
说明：scripts/ 目录现在不只是概念说明，还包含第一版可运行草稿。

文档层：
- `scripts/scan-incoming.md`
- `scripts/normalize-aliases.md`
- `scripts/generate-intake-status.md`
- `scripts/validate-registry-consistency.md`
- `scripts/validate-downstream-skill-skeleton.md`

可运行草稿：
- `scripts/normalize_aliases.py`
- `scripts/scan_incoming.py`
- `scripts/generate_intake_status.py`
- `scripts/validate_registry_consistency.py`
- `scripts/validate_downstream_skill_skeleton.py`

当前可运行草稿已验证的能力：
- alias 归一
- incoming 扫描
- 生成 intake status 并可直接写回 vault
- registry / archive / downstream skill skeleton 校验

当前限制：
- YAML 解析仍是针对当前 AKIRA 文件结构的轻量定制解析，不是通用解析器
- aliases 数据不全时，文件会落到 unresolved，这是数据问题不是脚本异常
- 写脚本时不要把 read_file 的带行号输出直接回写成源码，否则会污染脚本；应直接重写原文件

### scripts / tools
说明：scripts/ 目录现在不只是概念说明，还包含第一版可运行草稿。

文档层：
- `scripts/scan-incoming.md`
- `scripts/normalize-aliases.md`
- `scripts/generate-intake-status.md`
- `scripts/validate-registry-consistency.md`
- `scripts/validate-downstream-skill-skeleton.md`

可运行草稿：
- `scripts/normalize_aliases.py`
- `scripts/scan_incoming.py`
- `scripts/generate_intake_status.py`
- `scripts/validate_registry_consistency.py`
- `scripts/validate_downstream_skill_skeleton.py`

当前可运行草稿已验证的能力：
- alias 归一
- incoming 扫描
- 生成 intake status 并可直接写回 vault
- registry / archive / downstream skill skeleton 校验

当前限制：
- YAML 解析仍是针对当前 AKIRA 文件结构的轻量定制解析，不是通用解析器
- aliases 数据不全时，文件会落到 unresolved，这是数据问题不是脚本异常
- 写脚本时不要把 read_file 的带行号输出直接回写成源码，否则会污染脚本；应直接重写原文件

## 7. 最小原则
- 单药物 skill 必须挂在 Core 上运行
- 已有 skill 时直接三分流 integrate / hold / archive
- archive 不是垃圾桶
- aliases 必须先归一再判断 registry
- refusal 按具体药物计数
- 单药物 skill 命名统一用 `AKIRA-` 前缀
- 单药物 skill 统一采用“一个主 skill + references/data 文件”的结构
