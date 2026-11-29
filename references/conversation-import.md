# Local conversation import

输入只接受用户主动提供的 UTF-8 TXT/Markdown，或明确 JSON：
```json
{"messages":[{"role":"user","content":"Question"},{"role":"assistant","content":"Answer"}]}
```
JSON 支持 user/assistant/system/tool，content 必须为字符串，顺序不变。TXT/Markdown 只有行首 User: / Assistant: 会触发角色提取；正文中的嵌套示例也可能被误识别，必须人工审核。无角色标签则只归档，不猜提问。

HTML、PDF、多模态消息、ChatGPT 批量 mapping 导出先评估可靠性；脚本明确拒绝，不静默丢失内容。若转成 TXT，应记录转换方法、附件缺失和 partial-transcript，原始文件另行保留。

安装 skill 后从其目录调用（绝对根目录用自己的路径替换）：
```sh
python3 scripts/import_chatgpt.py   'Obsidian-Vault/10 ChatGPT Research Sessions/Import Inbox/session.txt'   --root /path/to/research --paper 'Example Paper' --date 2026-01-15   --topic 'Example Concept' --sections 'Section 1' --next-position 'Section 2'
```
日期为真实会话日期，例子日期不可直接当成用户进度。可用 --url 指定用户提供的来源链接，不会抓取该 URL。默认 partial-transcript；--completeness complete-export 仅在用户确认完整时使用。

产生 CR-YYYY-MM-DD-NNN 原文归档、逐字节 .raw.txt、Reading Session、每个提问的 Q&A 草稿、概念索引及 Progress Event。脚本只做结构化提取，中文概括、重要问题筛选、公式整理与已解决判断需 Codex 基于原文另做，并保持 unverified。不要声称离线脚本具备语义理解。

SHA-256 按原始字节去重；相同字节重导入返回原 ID。衍生笔记可人工修改，原文副本篡改或衍生文件缺失则报错。相同字节不能分配给另一篇文献；元数据错误应人工审核已有记录。少量空白改动会产生新哈希，不是语义去重。

项目锁阻止并发导入；普通写入异常回滚新文件。强制中断可能留下锁和未提交文件；确认没有导入进程后人工检查，勿自动删除研究资料。manifest 已提交但索引追加失败时，先检查归档与索引再人工补链接，不盲目重导入。
