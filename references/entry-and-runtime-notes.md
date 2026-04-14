# Entry and Runtime Notes

更新时间：2026-04-10

这页只是给主 SKILL 的入口结构做简短补充。

主 skill 现在固定保留：
- 入口
- 决策流
- 产出契约
- 调用条件

更细的规则分散在：
- intake-pipeline
- evidence-rubric
- field-mapping
- archive-and-tagging
- skill-existence-policy
- residue-and-aftereffects

scripts/ 目录当前先提供“概念脚本”层，不等于已落地自动化实现。

## 脚本落地经验
- 当把概念脚本推进成可运行的 `.py` 草稿时，优先直接用 `write_file` 写完整文件，不要把 `read_file` 的带行号输出原样回写进代码文件。
- 写完后立刻做一次冒烟测试：
  - `chmod +x scripts/*.py`
  - 逐个执行最小命令
- 常见坑：
  - shebang 前多出空行，导致脚本被 shell 而不是 python 解释
  - 在生成代码时误把换行转义写坏，造成 `unterminated string literal`
  - 别名字典里的模糊词（如单字母、短词）不应直接用于文件名扫描，否则会产生大量误命中
- 因此实际顺序建议是：
  1. 先补 active aliases
  2. 再写脚本
  3. 立即跑 scan / intake status / registry validate / skeleton validate 四类测试
