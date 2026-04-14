# Skill Existence Policy

## 1. 已有 skill
若药物对应 skill 已存在：
- 默认进入既有 skill 的资料分流流程
- 顺序为：detect -> classify -> score evidence -> map to schema -> integrate / hold / archive
- 不先统一进入候选池
- integrate 优先更新 references/data，必要时再修主 skill 摘要
- hold 用于证据弱、冲突大、语义模糊的内容
- archive 用于当前不进主结构但有重复价值的内容

## 2. 未有 skill
若未存在：
- 可询问是否建立
- 若资料量太少，不强建
- 只有当讨论具有结构化潜力时才主动询问，例如：
  - 用户明确要求建立
  - 该药物被稳定反复讨论
  - 已积累到足够初始资料
  - 该药物在后续系统中会频繁复用

## 3. 三次拒绝规则
若用户累计三次明确表示不建立某药物 skill：
- 之后默认不再主动询问该药物
- 仅在用户明确要求时再建立

## 4. 记录要求
- 拒绝次数应以具体药物为单位记录
- 已存在 skill 的资料分流结果应能区分 integrate / hold / archive
- 模糊词命中时，先做名称归一与歧义判断，再决定是否进入本规则
