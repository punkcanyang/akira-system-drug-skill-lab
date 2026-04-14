# validate downstream skill skeleton

概念脚本，不是最终实现。

目标：
- 校验下游单药物 skill 是否满足最小骨架

检查项：
- 是否存在 SKILL.md
- 是否存在 references/ 与 data/
- 是否挂接 Core 的共享坐标轴与回返框架
- 是否有基本信息 / 药理 / 偏移系统 / 时间阶段 / 风险与边界 / references-data 入口
- 是否有 update-log 或等价更新记录

输出：
- pass / fail
- missing sections
- repair suggestions
