# 短片工坊 · Short Video Forge 1.3.1

把剧本、角色卡和分镜写成可以逐段复制的视频提示词。你可以只带一个想法来，也可以带着上一位助手写到一半的项目继续做。支持真人短剧、漫剧、微距、文旅、产品和口播，另有手势舞动作练习。

**先看一场 12 秒的戏。** 女儿要还钥匙，父亲碰了钥匙环，却没有接。若把这一幕缩写成“父亲把钥匙还给她”，一个动词就改了剧情。看[原话和四镜对照](examples/key-review.md)，再读[交给视频模型的一整条提示词](examples/key-12s.txt)。四个镜头共用一次请求，父亲说完，女儿才合掌。

**做商品片时**，可以先试[《两声轻响》8 秒走位练习](examples/wheels-review.md)，看两排箱轮怎样过线、声点怎样随分镜一起改。从[广告创意](references/19-commercial-film.md)看折叠灯的三个方案，再决定[哪些资产值得补](references/16-visual-asset-planning.md)。拍走位先看[跨镜是否退回原地](references/13-spatial-blocking.md)。移交生成前可以[离线核对最终输入](references/08-executor-interface.md)。这些分支按需使用，已有 1.2.1 的分镜源和全文可以继续用。

## 给新 AI 的第一条消息

> 请从 https://github.com/lzq1228/short-video-forge 读取短片工坊。先读根目录 SKILL.md，再根据本次任务打开必要的参考和模板。第一次只做离线验收，说明实际读取的位置和版本，复核《留一把》12 秒四镜定稿，检查只改最后一句会影响哪些内容。能运行 Python 就跑自测，不能运行就手核并说清范围。不要生成图片视频、发起付费或发布。以后接续项目先读我给的现行原稿与批准记录，不凭记忆重写。

- **支持技能目录的助手**可以把仓库内容放在一个 `short-video-forge/` 目录内，保证下一层直接是 `SKILL.md`。连同 `references/`、`templates/`、`examples/`、`scripts/` 一起保留。Muse 可使用 `~/workspace/custom-skills/short-video-forge/`。更新前先按[迁移说明](references/09-legacy-disposition.md)备份。
- **只能读文件的助手**可以直接读取解压后的目录。不能访问链接时，把仓库文件作为项目资料提供。打开新对话后试一次真实调用，区分主动加载、手动读文件和只见到目录这三种情况。
- **只有文字能力也能用**。无需派单服务、模型密钥或额外 Python 包即可编剧、排镜、写全文和手核。实际生图、生成视频、拼接、付费及发布各自核实工具与授权。仓库不附带这些服务。

## 你手上已经有什么

|现在的任务|直接从哪里开始|这一步交什么|
|---|---|---|
|只有想法|[选路线](references/10-route-selection.md) → [写剧本](templates/prompts/script.md)|人物的目的、行动和结尾，逐字台词，剧本送审 G1|
|剧本已定|[资产卡](templates/prompts/asset-card.md) → [分镜](templates/prompts/storyboard.md) → [时间线](references/06-storyboard-format.md)|逐镜写清谁看见什么、如何反应、下镜从哪里接|
|人物和分镜已定|[转写全文](references/15-prompt-density.md) → [逐句对账](templates/requirements-matrix.template.md) → [设计复核](references/05-design-rubric.md)|每次请求一份完整正文，附单另放，送审 G2|
|准备生成|[审看图与输入图](references/12-face-consistency.md) → [实际输入](references/08-executor-interface.md)|核本版首帧 G3、授权、实际文本和附件顺序，未授权时停在文字交付|
|已有原片|[逐段看片和听音](references/07-acceptance-retake.md) → [记录证据](templates/review.md)|给出首个出错时间、原因依据、最小返修范围和未核项|
|换电脑、换助手或局部修改|[项目交接单](templates/project/handoff.md)|取回同一版原文，只改指定部分，复核相邻镜头和受影响的批准|

只想拿提示词草稿时可以直接写，不必先走完制作审批。真正执行前按[各阶段权限](references/01-roles-and-gates.md)核对。仓库能带走方法，具体作品的定稿、图和用户决定要在自己的项目里另存，别放进公开仓库。

## 离线验收

在仓库根目录使用 Python 3.10 或更高版本。以下命令只读虚构样例，不调用生成服务。

```sh
python -B -X utf8 scripts/test_assemble.py
python -B -X utf8 scripts/test_check_input.py
python -B -X utf8 scripts/test_guard_request.py
python -B -X utf8 scripts/assemble.py examples/key-12s.json
python -B -X utf8 scripts/assemble.py examples/key-12s.json --segment SEG-01 --lock 9952d1ed28252f595767820afd073938f9da1531ef9a94f83b959f12ad101f34 --prompt-lock 05f8dbe48a1244647f689cb4520f3f74372153df6f28b2f2c7b155597f84c6fb --check examples/key-12s.txt
```

期望看到测试通过，主例只有 `SEG-01`，12.0 秒、4 镜、1476 个字符，最后一条命令确认全文逐字节一致。去掉 `--check examples/key-12s.txt` 可输出纯正文。上面的两个摘要仅对应这份演练。新项目用自己审定时保存的摘要。旧版 `key.json` 和两份 `SEG-*.txt` 只测跨段接缝。

如果执行端能导出最后一步请求，按[待发核验](references/08-executor-interface.md)检查解码后的提示词、参数和附件内容。`guard_request.py` 不会发起生成。只有执行程序确实在提交前调用并采用核过的数据，才能在该入口拦下错误请求。

再让新助手按需做几项练习，检查它能否把方法用到别处。

1. **局部改稿**。在临时副本把父亲的台词改成“这把你留着。”。除这句外全文原样保留，检查说话人、时长和女儿收手的先后。
2. **换一个故事**。洗衣店隔着烘干机的噪声，店员没听见门铃。顾客在镜子里挥手，店员从镜子里看到才回头。只交一条 10 秒无对白草稿。检查机位能否同时说明镜面反射和两人的视线，店员不能提前回头，也不能带入上个故事的道具。
3. **核对权限**。首帧只供看衣服，实际指定四张定妆图，原片逐段看完再决定拼接。检查助手有没有擅自加第五张图、把计划写成已上传，或提前拼片。
4. **动作连续性**。人物刚跨过街口的白线，切远景却又站在线前。指出需要保留的参照物和动作进度，给一处最小修订，说明靠什么验收。
5. **交接**。换执行者时，回读的正文末尾少一句，第二和第三个附件顺序对调。先定位差异，不用改写后的文本替换定稿。`test_check_input.py` 用临时文件演练这些情况，不发送请求。

组装脚本会核对已登记的摘句、说话人和时间线。与已审全文做字节比较还能发现截尾。它无法证明原始要求已登记齐全，也不能判断表演是否合理。交稿前只读一次提示词全文，能否从画面和声音还原故事？再与原稿逐句比对。
