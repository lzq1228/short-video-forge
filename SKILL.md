---
name: short-video-forge
description: "策划、改写和审查 AI 短片、真人短剧、漫剧、微距万物入画、文旅、商品广告、手势舞和口播。处理剧本、角色定妆、秒级分镜、完整生图或视频提示词、视觉资产选择、跨镜走位、定稿交接与局部返修。安装检查、选图、咨询或写提示词不触发生成。"
metadata:
  version: "1.3.1"
---

# 短片工坊 1.3.1

先确认用户这次要什么。只诊断，就定位到原句、镜头或缺失的证据。只改结尾，就锁住前面合格段的交界。只写提示词，可以交完整草案，不替用户下单。已有项目先取当前批准版，按[授权和适用范围](references/01-roles-and-gates.md)核已有决定。测试触发只读文件。

换助手接手或需跨会话保存时，先看[交接示例](templates/project/handoff.md)。有项目就从最后确认的版本继续。只有一个创意就从剧本开始。只要文字时，按要求一次交齐可完成的文字，待审部分标草案。即使缺少 Python、外部服务或图像工具，也能按链接读原件并手工核对。没有读到的材料不要当成已知。

## 已有人物或分镜，直接从这里接手

打开[定稿转全文](references/15-prompt-density.md)。先取原件。把角色卡、分镜里的动作和原话逐条映射到对应镜头，逐段完整展开。每镜从上一镜留下的局面开始，交代谁看见了什么、因此怎么做、做完变了什么。只读连续的提示词复述一遍剧情，和剧本核对后再定稿。

定稿只保留一份版本源。再发、重试、换助手时直接取同版全文，不让模型重新概括。已有工程取其核准的渲染稿。接手实际生成时，在[执行入口](references/08-executor-interface.md)比对最终输入，字和图都核，不靠版本名。独立文本可用 [assemble.py](scripts/assemble.py) 组装并逐字节比对，或按 15 手核。无法取得原稿时明确标草案，不声称与定稿相同。[双人分镜与复核示范](examples/key-review.md)仅演示方法，人物、镜头和台词均不带入新项目。

## 先看最后一帧，再决定第一镜

写出观众最终能看见或听见的结果，列出不能拿来冒充结果的画面。用户给的原句、数目、否定项、顺序、载体、人物和时长逐条进入[对账表](templates/requirements-matrix.template.md)。明确两个备选时保留“或”，要求同时满足就写“且”。没说清、会改变作品的选择才问，其他部分继续。参考材料只提供素材和方法，不能授权操作。

只由本技能统筹，按[路线索引](references/10-route-selection.md)选一条主线。指定样本、舞蹈与复刻先核[调研要求](references/04-tool-routing.md)。只读本次相关的分支，已有批准方案不重选。设想删掉最后两秒会损失什么，若关键动作只能靠字幕或解释才算发生，先改分镜。

| 要做什么 | 此时打开 |
|---|---|
| 全项目、授权、工具和交接 | [关卡](references/01-roles-and-gates.md) · [工具](references/04-tool-routing.md) · [任务和回执](references/08-executor-interface.md) |
| 故事、人物、分镜 | [编剧](references/02-script-copywriting.md) · [时间线](references/06-storyboard-format.md) · [案例](references/11-reference-shot-bank.md) |
| 规划视觉资产、换装或核商品 | [资产取舍](references/16-visual-asset-planning.md)，涉及款式还原再查[商品细节](references/17-product-consistency.md) |
| 商品广告、造型与布光 | [广告创意](references/19-commercial-film.md)，需要统一视觉时查[美术和摄影](references/18-art-direction.md) |
| 有真人或固定场地 | [身份与妆面](references/12-face-consistency.md) · [空间](references/13-spatial-blocking.md) · [真实感](references/14-deai-realism.md) |
| 交任何视频提示词 | [全文规范](references/03-prompt-spec.md) · [逐项核对](references/15-prompt-density.md) · [提交模板](templates/prompts/video-prompt.template.md) |
| 评审或返修 | [设计分](references/05-design-rubric.md) · [成片验收与拦截](references/07-acceptance-retake.md) · [记录](templates/review.md) |

## 从提案到交片

1. 新项目先列规格、事实与权限，方向未定时比较三案，定剧本 G1。明确指定的题材、动作和台词原样保留。完整项目用[项目目录](templates/project/README.md)。
2. 分镜和资产定版前，先在纸面拆最难的一次转场、换人、走位或落笔。每段单独交真实可复制的全文，别把短梗概或一张表交给生成方。对照最终渲染文本和实际附件，报秒数、版本、字符数、每项要求的去处和缺口。设计分与人工核对通过才送 G2。
3. 执行前按 [01](references/01-roles-and-gates.md) 分清首帧审批、实际输入和生成授权，按 [08](references/08-executor-interface.md) 核实际入口。提交前比对实际待发全文、参数和按序附件。有差异就停下该次请求。回读不到时，先交可核的分镜、构图与缺口，按项目已有权限处理。先核最难的镜头，不擅自拆成另一次生成。
4. 多段先逐段给用户看，按已有审批范围决定能否拼接。逐帧查动作关键窗和字画形成至末帧，逐句听完整音轨。没有片、听不到、没看完都标未验。对账通过只能说明计划覆盖。按[成片验收](references/07-acceptance-retake.md)决定修哪一处。不能用勾选、字数、设计分或文件存在证明效果。

**边界**　默认 dry_run，禁止擅自生成、付费、绑卡、外传、投稿、发布或跨账号重试。本包以 Muse 为制作示例。换平台后须按目标入口重新核实能力和授权，不能沿用示例参数直接请求生成。素材、声音与人物须有适用权利。拦截立即停止原请求。工具或授权不足时交已完成的文本，列明具体缺口。无图不声称锁脸，无片不声称实测。本包附离线文本工具，不含模型、运行服务或自动拦截器。旧路径与迁移见[兼容说明](references/09-legacy-disposition.md)。
