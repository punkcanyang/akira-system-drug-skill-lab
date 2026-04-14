# Archive and Tagging

## 1. archive 的定位
archive 是三分流之一。
用于收纳：当前不进主结构，但具有潜在重复价值的内容。

它不是：
- 无条件堆料区
- 垃圾桶
- 主 skill 的替代品

## 2. 什么内容可以进 archive
可以进入 archive 的包括：
- 主观体验
- 行为偏移
- 关系偏移
- 价值偏移
- 药理 / 机制线索
- 冲突说法
- 文学性或比喻性表达
- 低确信但重复潜力高的信息

前提：
- 能定位到具体药物或明确的模糊状态
- 对未来检索或比较仍有价值
- 不只是一次性噪音

## 3. 什么内容优先不要进 archive
以下内容若无补充上下文，优先丢到 hold 或直接舍弃：
- 完全无法定位药物对象的模糊表达
- 纯情绪发泄且没有可复用结构
- 多药物、多阶段、多情境混在一起且无法拆开的材料
- 明显重复、且不新增任何信息的文本

## 4. 必带标签
每条 archive 至少带：
- drug_name
- source_type
- evidence_level
- topic
- confidence
- ambiguity
- date_or_context
- mapped_fields
- archive_reason

## 5. 建议附加标签
视情况补充：
- canonical_term_hit
- original_term
- route
- phase
- conflict_with
- related_skill
- residue_related
- needs_manual_review

## 6. 与三分流的边界
- integrate：字段清楚、证据足够，可进入主结构或附属文件
- hold：证据弱、冲突大、语义模糊，先挂起等待后续判断
- archive：当前不进主结构，但已有足够定位信息，且仍有重复价值

## 7. 归档原则
- 先完成 detect / classify / score evidence / map to schema，再决定是否 archive
- 进入 archive 的内容也要尽量标明映射字段，而不是只存原文
- 文学性表达可以 archive，但不能在没有额外支撑时提升为核心结论
- 冲突材料可以 archive，但要保留冲突来源和冲突点

## 8. 检索原则
archive 的价值在于未来可检索、可比对、可回收。
因此：
- 没标签的材料价值会急剧下降
- 模糊词必须保留原词与归一判断状态
- 与残留 / 后效有关的内容，尽量标 residue_related: true
