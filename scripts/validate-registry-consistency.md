# validate registry consistency

概念脚本，不是最终实现。

目标：
- 校验 registry / aliases / refusal / archive 之间的一致性

检查项：
- standard_name 是否统一
- skill_name 与 skill_path 是否存在
- aliases 是否指向有效标准名
- refusal tracker 中药物是否能回溯到标准名
- archive-index 中 related_skill / drug_name 是否自洽

输出：
- inconsistency list
- repair suggestions
