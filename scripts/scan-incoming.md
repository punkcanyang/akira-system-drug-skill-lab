# scan incoming

概念脚本，不是最终实现。

目标：
- 扫描 Obsidian `DrugReport/incoming/`
- 读取文件名与基础元信息
- 初步识别药物名
- 输出待归一化的文件列表

输入：
- incoming 目录路径
- aliases.yaml

输出：
- 文件清单
- 疑似药物名
- 标准名候选
- 模糊命中列表
- 待后续 ingestion 的队列
