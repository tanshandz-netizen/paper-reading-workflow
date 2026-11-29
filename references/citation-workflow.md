# Zotero → BibTeX → LaTeX

Zotero 可选。使用已连接的 Zotero 工具或桌面界面；禁止直接访问原生数据库。优先在 Zotero 修改源元数据，再生成 BibTeX；不要把手工删改自动生成文件当作长期修复。

1. 查出版者/作者的原始来源。分别核对作者、年份、文献类型、DOI/arXiv、版本、页码；标题页的丛书编辑不等于本书编辑，姓名后城市不可解析为姓氏。不能把不同版本默认当不同论文，也不能无证据合并不同作品。
2. 先导出测试文件，记录修改时间和 SHA-256。Zotero 改过元数据不代表磁盘文件已更新；确认实际内容与预期一致。
3. 检查重复键、同文献多键、漏项、特殊字符、绝对附件路径和引用依赖。扫描 main.tex 及 included chapters。若主文使用 natbib/plainnat，通常选择 Better BibTeX；biblatex 项目按实际后端选择导出格式，不随意改论文系统。
4. 附件路径用 Better BibTeX Export → Fields to omit from export 添加 file，保留原有列表。该偏好可能影响其他导出；不要误排除需保留的 note。用插件官方当前文档核对界面名称。
5. 版本/接收信息需输出到 BibTeX 时，可在主条目 Extra 使用 tex.note: 文本；实际导出后检查 note。仅有子级 Note 不保证导出。也可按用户明确决定仅在知识笔记保留，迁移报告注明保存位置，不能默认丢弃。
6. 备份正式 .bib 与主 .tex 的原始字节并记录 SHA-256，保留旧备份。把候选复制到隔离项目中的实际 bibliography 路径，主文件/章节保持一致，使用现有编译器验证；缺工具则注明未编译。
7. 展示精确候选哈希、差异和编译结果，在需要覆盖正式库时取得具体批准。执行前重新核对候选哈希；文件变更则原批准不可用于新版本。替换后核对字节、引用键和主文完整性。
8. 自动导出注册本身与迁移分开：用户授权后为指定 collection 创建唯一写入正式目标的 Keep updated 任务。管理 Automatic exports 中旧注册；新导出取消勾选不撤销旧注册。未看到配置证据不得声称已启用。
9. 不修改元数据就不能人为证明动态触发。记录真实变更前后文件内容与目标任务证据，或由用户明确授权可逆测试。时间戳更新本身不证明触发来自 Zotero。

每次报告分列：静态文件验收、候选编译、正式迁移、自动任务启用证据、动态触发证据。不能混为“同步完成”。

[BBT automatic export](https://retorque.re/zotero-better-bibtex/exporting/auto/)
[BBT export preferences](https://retorque.re/zotero-better-bibtex/preferences/export/)
[BBT Extra mappings](https://retorque.re/zotero-better-bibtex/exporting/extra-fields/)
