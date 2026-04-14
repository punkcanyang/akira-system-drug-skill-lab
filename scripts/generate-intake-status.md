# generate intake status

概念脚本，不是最终实现。

目标：
- 根据 incoming 文件与 registry 生成 intake status 页面

输入：
- incoming 扫描结果
- skill-registry.yaml
- aliases normalization 结果

输出：
- 每个药物的文件数
- 是否已有 skill
- 建议入口类型
- 建议下一步（integrate / hold / archive / create）
- 可写入 `DrugReport/Intake Status.md`
