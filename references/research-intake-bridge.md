# Research Intake Bridge

将 research-paper-writing 的研究方法论嫁接到药物 intake 流程，用于系统性文献检索、引用核验与证据提取。

## 何时触发

当 intake 流程遇到以下情况时，走 research intake 而不是纯对话 intake：
- 用户明确要求做文献调研（"帮我查一下 XX 的研究"）
- 某药物的证据等级不足，需要补充学术来源
- 现有 skill 中有标注 `[CITATION NEEDED]` 或 `待验证` 的条目
- 用户投喂了 DrugReport 但缺乏原始文献链接
- 需要更新已有 skill 的证据基础（新一轮文献检索）

不适用于：
- 用户只是随口提到某个药物，没有研究意图
- 纯主观体验讨论（不涉及学术文献）

## 方法论来源

核心方法提取自 research-paper-writing skill 的 Phase 1（Literature Review）：
- 迭代式文献搜索（breadth-then-depth）
- 引用 5 步核验流程
- 按方法论组织相关文献（而非逐篇罗列）
- 饱和度判断（>80% 重复即停止）

## Phase 1: 种子文献识别

从已有材料中提取种子：
- 检查现有 skill 的 references/ 和 data/ 中已有的 DOI/arxiv ID
- 检查 Obsidian DrugReport 中引用的来源
- 检查 aliases.yaml 中是否有学术来源标注

```bash
# 在 DrugReport 中搜索引用
grep -r "doi\|arxiv\|pmid\|pubmed" ~/.hermes/obsidian/Hermes\ Vault/DrugReport/ --include="*.md"
```

## Phase 2: 迭代式文献搜索

采用 breadth-then-depth 模式，最少 2 轮，最多 4 轮。

### Round 1 (Breadth)

4-6 个并行查询，覆盖不同角度：
- "[药物标准名] pharmacology mechanism"
- "[药物标准名] clinical review"
- "[药物标准名] subjective effects cognition"
- "[药物标准名] adverse effects risks"
- "[药物标准名] pharmacokinetics"
- "[药物类别] systematic review meta-analysis"

使用 `arxiv` skill 搜索学术论文，同时用 `web_search` 补充非 arXiv 来源（PubMed、临床数据库等）。

收集论文 → 提取关键术语和机制概念。

### Round 2 (Depth)

从 Round 1 发现中生成跟进查询：
- Round 1 中出现的新术语/新机制
- 最相关论文引用的其他论文
- 矛盾发现（不同研究结论不一致的领域）
- 交叉药物相互作用研究

### Round 3 (Targeted)

填补具体缺口：
- 缺失的基线/对照
- 最近 6 个月的并发研究
- 关键阴性结果（无效或有害的证据）

### 饱和度判断

如果一轮返回 >80% 已经见过的论文 → 搜索饱和，停止。
通常 2-3 轮足够；高度复杂药物（如多机制、多制剂分支）可能需要 4 轮。

## Phase 3: 引用核验（强制）

对每条引用执行 5 步核验，不允许从记忆生成引用：

```
引用核验（每条强制）:
1. SEARCH  → 用 Semantic Scholar 或 arxiv 搜索确认论文存在
2. VERIFY  → 在 2+ 个来源中确认（Semantic Scholar + arXiv/CrossRef/PubMed）
3. RETRIEVE → 通过 DOI 内容协商获取完整元数据（程序化获取，不从记忆生成）
4. VALIDATE → 确认你要引用的主张确实在论文中出现
5. ADD     → 将核验后的来源写入 data/evidence-map.yaml 或 references/
```

任何一步失败 → 标记为 `[CITATION NEEDED]`，不编造。

```python
# 通过 DOI 获取元数据
import requests

def doi_to_metadata(doi: str) -> dict:
    response = requests.get(
        f"https://doi.org/{doi}",
        headers={"Accept": "application/vnd.citationstyles.csl+json"}
    )
    response.raise_for_status()
    return response.json()
```

## Phase 4: 证据提取与映射

对每篇核验通过的论文，提取并映射到 Lab 的统一 schema：

提取字段：
- 药理机制（受体、转运体、酶）
- 剂量-效应关系
- 时间形态（onset / peak / offset / aftereffects）
- 认知/行为/情绪偏移
- 风险与不良反应
- 与已知信息的一致/矛盾点

映射规则：
- 直接对应现有 schema 字段 → 标记为 `candidate_integrate`
- 新机制/新发现不在当前 schema 中 → 标记为 `candidate_hold` + 添加注释
- 与已有证据矛盾 → 标记为 `conflict` + 保留双方来源

证据等级标记：
- A：系统综述、荟萃分析、教材级共识
- B：RCT、队列研究、高质量临床观察
- C：病例系列、大量一致主观报告
- D：病例报告、轶事、低质量来源

## Phase 5: 回写与迭代

核验通过的证据按 intake pipeline 的 integrate/hold/archive 分流：
- integrate：直接更新 drug skill 的 references/ 或 data/
- hold：证据不够强或有矛盾，先挂起并标注
- archive：有价值但当前不直接用，打标签存档

回写目标：
- `references/` → 人可读的研究笔记
- `data/evidence-map.yaml` → 结构化证据
- `data/` → 如有需要，新增专题数据文件

同步更新 `references/update-log.md`，记录：
- 检索日期
- 使用的查询
- 新发现的论文数
- 核验通过/失败数
- 影响了哪些现有判断

## 与标准 intake 的区别

| 维度 | 标准 intake | research intake |
|------|-----------|----------------|
| 来源 | 对话、本地报告 | 学术数据库、论文 |
| 深度 | 单次 intake | 迭代 2-4 轮搜索 |
| 核验 | 依赖用户标注 | 强制 5 步引用核验 |
| 输出 | integrate/hold/archive | 同上 + evidence-map 更新 |
| 触发 | 用户提及药物 | 用户要求查文献 / 证据不足 |

## 联动 skill

- `arxiv`：论文搜索、作者追踪、BibTeX 生成
- `ocr-and-documents`：读取 PDF 全文
- `blogwatcher`：跟踪药物研究相关的 RSS/博客更新
