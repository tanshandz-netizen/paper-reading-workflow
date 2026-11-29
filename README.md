# Paper Reading Workflow

可分享的 Codex skill：论文 → ChatGPT 精读 → 本地原文归档 → 可追溯知识笔记 → 可选 Zotero/LaTeX 引用验证。适用于不同学科，无需原作者的研究项目、账号或个人文件。

## Install
将本仓库下载为名为 `paper-reading-workflow` 的文件夹，放入 Codex 的个人 skills 目录（通常为 `~/.codex/skills/`）。确保其内部直接包含 SKILL.md。安装位置已有同名目录时先比较，不覆盖。重新打开会话后调用：

> 使用 $paper-reading-workflow，为我的论文建立阅读知识库，保留原文、来源、版本、未解问题和核验状态。

其他支持 SKILL.md 的工具可按各自安装说明加载；此包不自动配置任何应用。

## Run locally
Python 3.9+，运行脚本只用标准库。从下载的 skill 目录执行，替换 `/path/to/research` 为自己新建项目的位置：
```sh
python3 scripts/init_workspace.py --root /path/to/research
```
在 Obsidian 只打开新项目的 Obsidian-Vault 子目录。模板已复制至 99 Templates，可在内置 Templates 插件中指定该目录；无需社区插件。

将用户主动保存的会话置于该项目的 Import Inbox，然后执行：
```sh
python3 scripts/import_chatgpt.py   'Obsidian-Vault/10 ChatGPT Research Sessions/Import Inbox/session.txt'   --root /path/to/research --paper 'Your Paper Title' --date 2026-01-15
```
日期替换为实际会话日期。默认部分记录，原始字节保留，重复导入按哈希去重；AI 内容 unverified。脚本产生待整理结构，不会自动写出已核验的语义总结。

支持 TXT/Markdown 和明确 messages JSON；不直接支持整批 ChatGPT mapping、HTML、PDF 或多模态消息。ChatGPT 上传与导出由用户主动完成，skill 不获取 Cookie 或历史。Zotero/Better BibTeX/LaTeX 可选，PDF 标注同步不是本包功能。

## Develop and test
仅测试需要 pytest；在自己的虚拟环境安装 pytest 后运行：
```sh
python3 -m pytest tests -q
```
测试使用合成数据和隔离项目，不要求联网、Obsidian、Zotero 或 LaTeX。

## Privacy and scope
仓库不包含真实论文 PDF、会话、研究笔记、私人附件路径或凭证。用户项目资料默认本地保存；上传私人材料需另行授权。正式参考文献库覆盖必须对应备份、差异和具体候选批准。自动导出启用与动态触发验证分开报告。

本包不安装系统软件，不修改 Zotero 数据库，也不配置云同步。可复制的操作与来源规范见 references/。
