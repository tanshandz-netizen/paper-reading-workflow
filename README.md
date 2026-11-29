# Paper Reading Workflow｜论文精读与研究知识库工作流

**把论文阅读和 ChatGPT 讨论，整理成有来源、可追溯、能继续使用的研究笔记。**

这是一个可安装到 Codex 的通用 **skill（技能包）**。它提供研究流程、笔记模板和本地导入脚本，适合希望用 **ChatGPT 精读论文、Obsidian 积累知识、Zotero 管理文献、LaTeX 写作** 的同学。可以从最简单的“论文 + 本地笔记”开始，其他工具按需加入。

它不绑定某所学校、某个课题或某篇论文，也不需要原作者的研究资料或账户。

## 为什么做这个项目？

读论文时，经常会遇到这些问题：

- 和 ChatGPT 讨论了很多次，但重要解释散落在聊天中，之后找不到。
- 保存了整段对话，却没有整理成自己的概念、问题和推导笔记。
- 不清楚哪些是论文原始结论，哪些只是 AI 的额外解释。
- 忘记上次读到哪一页，或者把“看过摘要”误记为“读完全文”。
- 文献进入 Zotero 后，引用键、版本备注和 LaTeX 参考文献库仍然对不上。

这个 skill 把上述环节连起来，帮助研究者留下**原始材料、精炼知识、证据来源和下一步动作**。

## 谁适合使用？

- 正在写毕业论文、课程论文或开展研究项目的学生。
- 需要反复精读英文论文，并用中文理解和记录的人。
- 希望长期积累概念、方法、问题和研究想法的人。
- 已经使用 Obsidian、Zotero 或 LaTeX，希望把工作流连接起来的人。

数学、统计、计算机、生物等不同学科都可以使用；具体解释和核验方法应结合各学科调整。未使用 Zotero 或 LaTeX，也可以使用核心阅读与归档流程。

## 一次完整的使用流程

```mermaid
flowchart TD
    A[取得论文并核对版本] --> B[按实际页或章节精读]
    B --> C[与 ChatGPT 讨论]
    C --> D[用户主动保存本地对话导出]
    D --> E[脚本保留原文并生成结构化草稿]
    E --> F[Codex 整理概念、问题与推导]
    F --> G[用户核验并记录真实进度]
    G --> B
    G --> H[可选：引用检查与写作交接]
```

1. **文献入库**：保留合法取得的论文，记录标题、作者、年份、DOI/arXiv 和版本。
2. **逐段精读**：围绕实际提供的页或章节，区分原文、翻译、解释、假设和未解问题。
3. **保存讨论**：将自己主动复制或导出的 ChatGPT 会话放入项目的 Import Inbox。
4. **原文归档**：脚本保存原始字节、会话编号、结构化阅读记录和 Q&A 草稿。
5. **知识沉淀**：让 Codex 根据原文提炼概念、重要问题、推导和研究想法，并链接回来源。
6. **继续研究**：记录真实阅读位置、待核验内容和下一次阅读目标；需要时再衔接引用管理与写作。

## 能做什么？哪些需要人工完成？

| 能力 | 实际实现方式 | 需要注意 |
|---|---|---|
| 新建本地阅读工作台 | `init_workspace.py` 创建 Dashboard、索引、目录和模板 | 已有项目应增量适配，不覆盖原有笔记 |
| 导入 ChatGPT 阅读会话 | `import_chatgpt.py` 处理本地 TXT、Markdown、明确 JSON | 用户主动提供导出，不自动读取聊天历史 |
| 保留原文与顺序 | 保存逐字节副本、会话 ID 与原始记录 | 原文不完整时默认标记为部分记录 |
| 避免重复导入 | 对原始字节计算 SHA-256 | 这是字节去重，不是语义去重 |
| 生成阅读记录与 Q&A 草稿 | 按可识别角色及消息顺序提取 | 草稿不代表问题已解决或答案正确 |
| 整理概念、推导与研究想法 | 由 Codex 按 skill 指引，基于原文整理 | 不是离线脚本自动理解论文；AI 内容默认待核验 |
| 维护阅读进度 | 生成进度事件，再按真实证据审核合并 | 不因生成摘要而自动标记全文已读 |
| 核对 Zotero–LaTeX 引用流程 | 提供元数据、引用键、备份、差异及隔离编译的操作规范 | 不是内置的一键同步服务，依赖现有工具与用户授权 |

**核心区别：脚本负责可靠地保存和组织材料；Codex 协助解释与整理；研究者负责核验和学术判断。**

## 会得到哪些文件？

初始化后的研究项目以 `Obsidian-Vault/` 为笔记根目录，主要包括：

```text
Obsidian-Vault/
├── 00 Dashboard/                 研究入口
├── 02 Literature/                文献笔记与阅读队列
├── 03 Concepts/                  概念笔记
├── 10 ChatGPT Research Sessions/
│   ├── Import Inbox/             用户提供的本地导出
│   ├── Conversation Archives/    原始会话与原始字节副本
│   ├── Reading Sessions/         每次精读的结构化记录
│   ├── Questions and Answers/    独立问题卡片
│   ├── Derivations/              推导记录
│   └── Reading Progress/         待审核的阅读进度事件
├── 98 Attachments/
└── 99 Templates/
```

内置六类模板：**文献、精读会话、概念、推导、研究想法、每周回顾**。脚本不会替你填写虚构的研究成果，也不会批量生成看似完成的学术内容。

## 安装与第一次使用

### 1. 安装 skill

下载本仓库，将文件夹命名为 `paper-reading-workflow`，放入 Codex 的个人 skills 目录（通常为 `~/.codex/skills/`）。确认该文件夹内部直接包含 `SKILL.md`，避免 ZIP 解压后多套一层目录。

安装位置已有同名文件夹时，先比较版本，不直接覆盖。重新打开会话后，可以这样调用：

> 使用 $paper-reading-workflow，为我的研究建立本地论文阅读知识库。先检查现有文件，解释使用中文，文件名和学术术语使用英文。

其他支持 `SKILL.md` 的工具，可以按各自的安装方式加载；本包不自动配置应用。

### 2. 创建独立的研究项目

运行脚本需要 **Python 3.9+**，只使用标准库。从下载的 skill 文件夹执行：

```sh
python3 scripts/init_workspace.py --root /path/to/research
```

将 `/path/to/research` 替换为自己的新项目路径。**安装 skill 的目录和存放研究资料的项目目录是两个位置。** 初始化器遇到已有目标文件会拒绝覆盖；已有知识库应交由 Codex 检查并适配。

如果使用 Obsidian，只把项目内的 `Obsidian-Vault/` 子目录作为 Vault 打开。内置模板已复制到 `99 Templates`，可在 Obsidian 内置 Templates 插件中指定该目录，无需社区插件。

### 3. 导入第一次阅读对话

把主动保存的会话放到项目的 Import Inbox。从 skill 文件夹运行：

```sh
python3 scripts/import_chatgpt.py \
  'Obsidian-Vault/10 ChatGPT Research Sessions/Import Inbox/session.txt' \
  --root /path/to/research \
  --paper 'Your Paper Title' \
  --date 2026-01-15
```

项目路径、论文标题和日期均需替换；示例日期不是默认阅读日期。也可以直接让 Codex 帮你执行：

> 使用 $paper-reading-workflow，导入我指定的本地阅读会话，保留原始记录，再整理重要问题、概念与推导。每项内容链接回原文，不自动认定 AI 解释正确。

### 4. 继续阅读，而不是只堆积归档

> 请依据刚导入的阅读记录，整理我尚未解决的问题，记录实际读到的章节和下一阅读位置；把可复用概念写成独立笔记，并保留来源与假设。

## 支持什么输入？

- UTF-8 TXT / Markdown：原文完整归档；只有行首 `User:`、`Assistant:` 标签触发角色提取，嵌套示例可能误识别，需审核。
- 明确的 JSON 消息数组，例如：

```json
{
  "messages": [
    {"role": "user", "content": "原始问题"},
    {"role": "assistant", "content": "原始回答"}
  ]
}
```

JSON 支持 `user`、`assistant`、`system`、`tool`，`content` 必须为字符串。无可靠角色标签的文本仍可归档，但不会猜测哪些内容是问题。

**整批 ChatGPT mapping 导出、HTML、PDF 和多模态消息不直接由导入脚本解析。** 应先评估并转换，明确记录附件缺失或提取局限，不能声称完整导入。详见 [会话导入说明](references/conversation-import.md)。

## Zotero 和 LaTeX 是怎样衔接的？

可选引用工作流包括：

- 核对作者、年份、DOI、arXiv、版本、页码，以及编辑者等角色信息。
- 检查重复文献、重复引用键、缺失条目与本机附件路径。
- 先导出测试 `.bib`，再对照论文中的引用。
- 覆盖正式库前保存原始备份、SHA-256 和具体差异。
- 有现成工具时，在隔离项目中编译候选；工具缺失则注明未执行。
- 区分“静态检查通过”“自动导出已启用”“真实动态触发已验证”。

这些是供 Codex 执行的工作规范；本包没有独立的自动引用同步程序，也不会自行修改 Zotero 数据库。详见 [引用工作流](references/citation-workflow.md)。

## 能力边界与数据保护

- 不自动登录 ChatGPT，不抓取 Cookie，也不获取全部会话历史。
- 不自动上传私人论文、对话或研究笔记；外部上传需用户另行明确授权。
- 不提供 Zotero PDF 标注到 Obsidian 的自动同步。
- 不自带向量数据库、RAG 检索服务或完整文献搜索引擎。
- 不把 AI 回答当作已核验结果，不把实验观察当作证明。
- 不擅自安装系统软件、配置云同步或覆盖正式参考文献库。

默认 `verification_status: unverified`；只有具备明确依据并经审核，才可改变核验状态。公开仓库仅包含通用代码、模板、说明及合成测试，不包含私人研究资料。

## 测试与复现

当前版本已通过 **14 项测试**、官方 skill 格式校验，以及隔离的生物学合成案例命令行复现检查。测试覆盖原文保留、重复导入、错误输入、衍生笔记缺失、路径边界和已有文件保护。

仅开发测试需要 pytest；在自己的虚拟环境安装后，从仓库目录运行：

```sh
python3 -m pytest tests -q
```

测试不依赖网络、Obsidian、Zotero 或 LaTeX。通过测试不代表 AI 学术解释已被证明正确。

## 仓库导航

| 文件或目录 | 用途 |
|---|---|
| [SKILL.md](SKILL.md) | Codex 加载的技能入口与规则 |
| [scripts/](scripts/) | 工作台初始化与本地会话导入 |
| [assets/templates/](assets/templates/) | 六类研究笔记模板 |
| [references/conversation-import.md](references/conversation-import.md) | 输入格式、去重机制及导入限制 |
| [references/research-workflow.md](references/research-workflow.md) | 精读提示、证据规范及研究交接 |
| [references/citation-workflow.md](references/citation-workflow.md) | Zotero–LaTeX 引用核验与迁移规范 |
| [tests/](tests/) | 使用合成数据的复现测试 |
