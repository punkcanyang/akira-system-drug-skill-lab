# Field Mapping

## 1. 目的
把 intake 到的药物信息映射到统一字段，供后续 integrate / hold / archive 判断使用。
映射发生在：detect -> classify -> score evidence 之后，分流之前。

## 2. 映射总原则
- 先映射，再决定 integrate / hold / archive
- 主观体验、药理机制、风险边界分层记录，不混写
- 不因机制推断直接覆盖体验层
- 不因单次体验直接上升为稳定规律
- 未知可留空，不伪补
- 有冲突时先保留冲突点，再决定 hold 或 archive

## 3. 固定字段簇
优先映射到以下字段簇：

### 3.1 core_identification
- standard_name
- aliases
- category
- status

用途：
- 名称归一
- skill 检查
- 基础身份识别

### 3.2 pharmacology
- receptor_actions
- transporter_actions
- metabolism
- interaction_notes

用途：
- 放药理、受体、转运体、代谢、交互风险

### 3.3 mechanism_hypothesis
- core_mechanisms
- uncertainty

用途：
- 放较抽象的机制判断
- 不与已确认药理事实混成一层

### 3.4 timing
- onset
- peak
- duration
- aftereffects_window

用途：
- 放时间阶段与相位差
- 避免把动态过程写成静态总效果

### 3.5 dose_range
- threshold
- common
- high
- route_notes

用途：
- 放剂量与路径相关说明
- 若当前资料不可靠，可留空或降级到 hold

### 3.6 shift_mapping
- cognitive_shift
- value_shift
- social_shift
- behavioral_shift

用途：
- 放偏移系统主体
- 与单药物 skill 的固定章节保持一致
- 不把不同偏移面向混成一个笼统“主观效果”

### 3.7 dimension_return_residue
- entry_depth_tendency
- reality_return_resistance
- reality_return_triggers
- residue

用途：
- 放维度进入、现实回收、后遗残留相关内容
- 与 Core 的回返框架保持兼容

### 3.8 risks
- acute
- chronic
- interaction
- dependency

用途：
- 单列风险与边界
- 不被快感、创造性或偏移描述覆盖

### 3.9 evidence_state
- strongest_sources
- conflicts
- open_questions

用途：
- 记录证据最强处、冲突点、未解决问题
- 为 hold / archive 提供依据

## 4. 常见内容怎么映射
- 正式名、别名、黑话、类别 -> core_identification
- 受体、递质、代谢、药理交互 -> pharmacology
- 对机制的推断性总结 -> mechanism_hypothesis
- 起效、峰值、回落、后效 -> timing
- 剂量、给药路径、剂量差异 -> dose_range
- 认知 / 价值 / 社会 / 行为偏移 -> shift_mapping
- 维度进入、回收阻力、回收诱因、残留 -> dimension_return_residue
- 急性风险、长尾风险、混用风险、依赖相关 -> risks
- 证据强弱、冲突来源、未解问题 -> evidence_state

## 5. 与三分流的关系
- integrate：字段较清楚，证据足够，可直接挂到 skill / references / data
- hold：字段能大致定位，但证据弱、冲突大、语义模糊
- archive：字段可定位，但当前不适合进主结构，且仍有重复价值

## 6. 何时不要强行映射
以下情况不要硬塞进主字段：
- 纯比喻性表达且无稳定可复用信息
- 单次情绪化话语，无法判断对应面向
- 模糊词未完成歧义消解
- 内容同时混合多个药物、阶段、情境而无法拆开

这类内容应优先考虑 hold 或 archive，而不是伪精确映射。
