# Reusable research loop

## Paper intake and reading
Zotero/本地目录保存合法取得的原论文。知识笔记记录版本、来源、定位及未解问题。不要默认把用户论文上传到 ChatGPT；用户选择上传哪些文件和使用哪个账户，skill 不获取全部历史。

可复制给 ChatGPT：
> 我提供的是论文的指定页/节。请分别给出原文定位、中文解释、符号与假设、推导缺口、可检查的例子和未解问题。论文原始结论与额外解释分开；看不到的页面不要补写。最后列下一阅读位置与需原文核验的内容。

可复制给 Codex：
> 请使用本地导出生成原文归档，再从中整理精炼知识。每项解释链接回原始会话和文献定位。保留我原来的问题顺序；区分用户推导、论文证明和 AI 补充，不自动确认正确。

## Evidence model
来源类型：paper-source / official-document / user-note / ai-explanation / ai-suggestion / experiment-observation / verified-result / supervisor-feedback。
核验状态：unverified / partially-verified / verified / needs-correction。verified 需说明谁审核、依据和位置；元数据核验与学术命题核验分开。

每条关键解释保留：paper ID、版本、页/节定位、session ID、概念链接、假设、验证状态。页码未知就留未知。研究想法初始 proposed，未获导师批准就明确标注。实验结果描述数据、参数和实际检查，不等同证明。

## Research/writing handoff
每次结束记录真实阅读位置、未解问题、待核验公式与下次动作。每周按证据写周报。正式正文引用回原论文/教材，不能只引用 AI 回答。学习状态、引用系统状态与论文成果状态分别维护。

## Reproducibility check
以不同学科的合成文本在临时项目测试导入、重复导入、原始字节、角色顺序、缺失/不支持输入、路径边界。示例不能混入真实研究库。最终分享仅发布通用 skill，不发布用户原始资料或历史备份。
