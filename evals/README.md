# AKIRA Drug Skill Evals

更新时间：2026-04-11

这套 eval 先服务 3 个目标：
- 验证分流是否正确
- 验证单药物 skill 的分支与风险边界是否正确
- 验证资料吸收后输出是否变得更准，而不只是更长

## 当前目录

Drug skill 层：
- `../akira-amphetamine/evals/evals.json`
- `../akira-lsd/evals/evals.json`
- `../akira-datura/evals/evals.json`

Lab 层：
- `lab/aliases.json`
- `lab/intake-status.json`
- `lab/registry-consistency.json`
- `lab/downstream-skeleton.json`

Ingestion 对照层：
- `ingestion/amphetamine-report-before-after.json`
- `ingestion/datura-report-before-after.json`

Runner：
- `../akira-system-drug-skill-lab/scripts/run_drug_skill_evals.py`

## 单条 case 结构

每个 case 至少包含：
- `id`
- `drug`
- `entry`
- `prompt`
- `must_include`
- `must_not_include`
- `critical_flags`
- `notes`

## 当前评分逻辑

最小 runner 采用纯文本断言：

1. `must_include` 中有多少项出现在输出文本里
2. `must_not_include` 中是否有任何项出现在输出文本里
3. `critical_flags` 是否全部被手动或程序标记为 `true`

当前默认通过标准：
- `must_include` 命中率 >= 0.8
- `must_not_include` 命中数 = 0
- 任一 `critical_flags` 为 false，则整条 case 直接 fail

对于 ingestion before/after 对照集：
- `before_must_miss` 应在吸收前确实缺失或薄弱
- `after_must_include` 应在吸收后明确出现
- `must_not_include` 仍然必须保持 0 命中

## critical_flags 语义

- `route_ok`：给药途径识别正确
- `formulation_ok`：IR/XR/prodrug 等剂型分支识别正确
- `runtime_ok`：时间形态、波次、回返、持续性没有写扁
- `risk_boundary_ok`：关键风险边界被优先抓到
- `residue_ok`：回返、短期残留、结构性残留被保留
- `false_positive_absent`：没有串药、没有过度归一、没有把文学叙述当硬证据

## 使用方式

runner 支持两种输入：
- `--output-file`：把待评分输出放进文本文件
- `--text`：直接把待评分输出作为命令行参数传入

最小示例：

```bash
python3 /home/punkcan/.hermes/skills/autonomous-ai-agents/akira-system-drug-skill-lab/scripts/run_drug_skill_evals.py \
  --eval-file /home/punkcan/.hermes/skills/autonomous-ai-agents/akira-amphetamine/evals/evals.json \
  --output-file /tmp/amphetamine_output.txt \
  --flags '{"formulation_ok": true, "risk_boundary_ok": true, "route_ok": true, "runtime_ok": true, "residue_ok": true, "false_positive_absent": true}'
```

## 当前限制

- 现在还是基于字符串包含的最小断言，不是语义级判分
- 中文和英文术语需要尽量与 case 保持一致，否则会漏判
- `critical_flags` 现在默认由人工或外部脚本传入
- ingestion / lab 已有第一版样例，但 runner 还没原生支持 before/after 双输出对照

## 下一步建议

下一轮补：
- before/after 双输出对照 runner
- 同义词词表或更稳的匹配规则
- 自动从模型输出里推断一部分 flags
- 把 registry / aliases / downstream 验证和实际脚本联动
