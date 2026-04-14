# AKIRA-System-Drug-Skill-Lab

AKIRA 系列的药物资料工厂，负责药物识别、资料 intake、证据等级、字段映射、资料分流、单药物 skill 创建与更新规则。

**Author:** AKIRA & Punkcan  
**License:** MIT  
**Designed for:** [Hermes Agent](https://github.com/nousresearch/hermes-agent)

---

## 安装（Hermes-Agent）

1. 将本 skill 目录放到 `~/.hermes/skills/autonomous-ai-agents/akira-system-drug-skill-lab/`
2. 确保目录包含 `SKILL.md`（主规则文件）及 `references/`、`data/`、`templates/`、`scripts/` 等子目录
3. 依赖：AKIRA-System-Core
4. 重启 Hermes 或让它重新扫描 skills 即可生效

如果使用 Hermes 的 skill 安装机制，skill 名称应为 `akira-system-drug-skill-lab`。

---

## 跨 Agent 适配

如果不是 Hermes-Agent，需要调整以下几点：

1. **Skill 发现机制**：Hermes 通过 `SKILL.md` 的 frontmatter（name、description、tags）做自动索引。其他 agent 需要自行实现对应的加载逻辑，或将 SKILL.md 内容导入到自己的 skill/prompt 系统中。

2. **SOUL.md / USER.md 入口**：本 skill 依赖在 SOUL.md 或 USER.md 中插入 `<!-- AKIRA:BEGIN -->` 入口块。非 Hermes 系统需要找到等价的人格注入点（如 system prompt、persona 文件），并将入口块内容适配到对应格式。

3. **文件路径约定**：Hermes 假设 `~/.hermes/skills/` 为 skill 根目录。其他 agent 需要修改所有相对路径引用，或创建符号链接兼容。

4. **references / data 加载**：SKILL.md 中标注的 `references/` 和 `data/` 文件需要按任务按需加载。如果没有延迟加载机制，可以在初始化时一次性加载，或将其内容内联到主 prompt。

5. **scripts / 工具链**：部分 skill 包含 Python 脚本（如 `scripts/` 目录）。这些脚本依赖 `hermes_tools` 库；非 Hermes 环境需要替换为等价的文件读写和 shell 执行接口。

6. **LLM 指令风格**：本 skill 的指令面向 Hermes 的人格框架（拟人化认知模型、价值系统、神经递质基线等）。其他 agent 如果没有类似的内在模型，可以将结构性描述保留为框架参考，去掉人格化措辞。

---

## AKIRA 系统结构

AKIRA 由多个 skill 组成分层系统：

| Skill | 角色 |
|---|---|
| AKIRA-System-Core | 底盘：基线结构、坐标轴、回收系统、输出映射 |
| AKIRA-System-Drug-Skill-Lab | 药物资料工厂：intake、证据分级、单药物 skill 生产 |
| AKIRA-LSD / Datura / Amphetamine | 单药物偏移 skill |
| akira-system-eva | 人物/视角 skill 蒸馏工厂 |
| akira-person-* | 具体人物视角 skill |

---

## Links

- 🌐 [punkcan.art](https://punkcan.art/)
- 𝕏 [@punkcan](https://x.com/punkcan)
