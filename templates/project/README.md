# 工程目录与读取顺序

新项目在获准项目目录中保留 brief、事实来源、角色和场地卡、剧本、分镜、`ledger/requirements-matrix.json`、按版冻结的文本源和每段原文、审批记录及回执。沿用现成工程时保留原路径和 schema。不要把运行产物写回技能目录。

1. 先读[当前要求](../requirements-matrix.template.md)和已批准原件，再用[剧本](../prompts/script.md)、[资产卡](../prompts/asset-card.md)、[分镜](../prompts/storyboard.md)建立可核对关系。
2. 对照[生图](../prompts/image-prompt.template.md)与[视频](../prompts/video-prompt.template.md)保留实际全文，对比用户确认的版本。参数和审批见[接口](../../references/08-executor-interface.md)。
3. 按[复核单](../review.md)核实际结果。没有生成就只交文本和待验项。
