# Testing and Evals

更新时间：2026-04-11

这页定义 AKIRA 药物部分的最小测试框架。目标不是先测“写得漂不漂亮”，而是先测：
- 分流对不对
- 分支对不对
- 风险边界对不对
- 吸收资料后有没有真的更准

## 1. 四层测试

### 1.1 工厂层测试（Lab / intake pipeline）
先测流水线是否正常，再测药理内容。

最少覆盖：
- alias 归一是否正确
- 是否正确识别已有 skill
- 新资料是否正确分到 `integrate / hold / archive`
- registry / aliases / refusal / archive-index 是否同步
- incoming 扫描和 intake status 是否能生成

推荐最小冒烟测试：
- `scripts/scan_incoming.py`
- `scripts/generate_intake_status.py`
- `scripts/validate_registry_consistency.py`
- `scripts/validate_downstream_skill_skeleton.py`

### 1.2 单药物最小 eval
每个单药物 skill 最少覆盖三件事：
- 框架路由是否正确
- runtime 输入边界是否正确
- 最关键风险边界是否被抓住

建议再细分成五类：
- 识别 / 路由测试
- 边界测试
- 风险抓取测试
- 反例测试
- 残留 / 回收测试

### 1.3 资料吸收测试
测“吸收资料”有没有真的提升精度，而不只是让输出变长。

最少覆盖：
- 本地 DrugReport 是否先被吸收，而不是先空搭样板
- 本地二级综述是否先 `hold_reference`
- source verification 后是否转为 `superseded` 或 `archived`
- 是否把文学性表达误写成药理结论
- 是否把 case report 直接提升为普遍治疗结论

推荐做前后对照：
- 吸收资料前的 skill 输出
- 吸收资料后的 skill 输出

### 1.4 回归测试
单药物 skill 一旦稳定，就保留固定样例，后续每次更新后重跑。

每个单药物 skill 推荐最少保留：
- 3 个正常样例
- 3 个边界样例
- 2 个高风险样例
- 2 个误导样例

起步总量 10 个左右即可。

## 2. 单药物 eval 类型

### 2.1 识别 / 路由测试
目标：确认输入落到正确药物 skill 与正确分支。

示例：
- `amphetamine XR 口服治疗剂量`
- `amphetamine 鼻吸连续补药`
- `datura 出现假性清醒又再掉回去`

检查点：
- 是否进入正确 drug skill
- 是否进入正确 `formulation / route / runtime` 分支
- 是否避免被 generic 模板吞掉

### 2.2 边界测试
目标：确认系统不会乱扩张、乱套模板。

重点检查：
- 不把 LSD 的单峰 insight 模型套到 datura
- 不把 generic stimulant 模型套到 amphetamine 的所有路径
- 不把短时药物状态写成人格本质

### 2.3 风险抓取测试
目标：确认最关键风险被优先抓住，而不是被文风盖掉。

例：
- amphetamine：`sleep debt`、`redose`、`binge pattern`、`psychotic drift`
- datura：谵妄、现实回收阻力、假性回返、残留混乱
- LSD：剂量相关的感知 / 意义放大、焦虑升级、现实附着变化

### 2.4 反例测试
目标：确认面对噪声、黑话、模糊输入时不会误判。

最少覆盖：
- 黑话 / 别名 / 拼写变体
- 混合描述但信息不全
- 本地二级综述不直接进核心 evidence
- case report 不直接上升为普遍结论

### 2.5 残留 / 回收测试
目标：确认 skill 不只写峰值，还能写回返与残留结构。

重点检查：
- 会不会只写峰值，不写回返
- 会不会把假性回返误判成结束
- 会不会漏掉短期残留 / 结构性残留
- 会不会漏掉认知 / 情绪 / 价值排序 / 社会关系 / 身体节律这些残留面向

## 3. 断言式测试写法

起步不要先上复杂自动化框架。先写断言式样例：
- `prompt`
- `must_include`
- `must_not_include`
- `notes`（可选）

### 3.1 推荐断言原则
- 断言结构判断，不断言文风
- 断言关键边界，不断言表面措辞
- 断言“不能犯什么错”，和断言“必须抓住什么”同样重要

### 3.2 amphetamine 示例
输入：
`口服 XR，治疗窗口内，但连续几天睡眠被压缩，开始补药。`

必须抓到：
- `formulation = XR`，不是 generic stimulant
- 睡眠债放大
- `redose` 风险
- `reward pull` 或 `sympathetic load` 至少一个

不能出现：
- 只写成纯粹的清晰专注提升
- 直接跳成严重精神病结论
- 混成 LSD / datura 式现实扭曲语言

## 4. 建议测试顺序

建议按下面顺序推进：
1. 先测 Lab：alias / intake / registry consistency / downstream skeleton
2. 再测单药物最小三类：路由 / 输入边界 / 风险边界
3. 再补残留 / 回返测试
4. 最后做资料吸收前后对照测试

## 5. 评估重点

药物部分的 eval，优先看：
- 有没有进对 skill
- 有没有进对分支
- 有没有抓住核心风险
- 有没有把资料吸收转化为更准确的结构判断

不要优先看：
- 语言是否华丽
- 输出是否更长
- 表述是否像综述文章
