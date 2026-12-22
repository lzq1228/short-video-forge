# 07 验收、抽帧与返修

> **二期修订版（经用户 2026-12-20 19:24 批准合并生效）**：补身份/细节分栏、第一漂移时间、安全错误码、官方延伸/尾帧规则、用户授权闸门。依据见 `phase2-审查/01`、`02`、`03`。
> **三期「去 AI 味」修订建议稿（待用户批准后合并）**：加「去 AI 味/真实感」验收、`no speech`/`no music` 复核、升频/字幕顺序、成本/留片率纪律。详见 `14-deai-realism.md`。

## 一、生成后立刻做的 7 件事（每段、每版）

1. **技术探针**：`ffprobe` 看时长、分辨率、帧率、音轨、编码；核对 `28.0s`、`720p`、`24fps`、有无音轨。实测值与任务单参数不一致 → 记失败，不猜原因。
2. **抽帧**：每镜取 `起始 + 中点 + 动作高峰 + 结束`，**另每 1 秒一帧**，每个转场/接缝交界 ±1 帧；组成 contact sheet（每镜一张拼图）。帧图存 `projects/<id>/receipts/<task_id>/frames/`，不写入资产卡。
3. **逐镜人眼核查**（不能只看缩略图）：
   - 脸（**身份**）：对照唯一脸部参考的「四锚」——脸型/下颌、眼形眼距、鼻形、唇形+眉/发际/耳等固定特征；是否同一张脸、是否漂移/幼态/磨皮；**第一漂移时间**（秒）；身份与细节（配饰/图案/道具）**分栏记**；
   - 妆/肤/发：肤色提亮、腮红/眼妆加重、唇色变深、美颜磨皮、眼变大、脸圆、笑容变大；服装件数/图案/长度；
   - 动作：谁施力、谁承接、有没有多做/少做/反做；手指数量；是否按参考动作；
   - 运镜：是否按 previs/@Video1 的起幅→落幅走；有无静帧推拉、跳切；**prompt 与 previs 冲突时以成片为准**；
   - 场景/空间：门窗左右、家具/道具数量与位置、人物站位与画面左右、轴线/视线、持物手；反打单独核左右；
   - 接缝：同场用 `previous_video` 延伸时，**不是查尾帧图片而是查拼接后 0–2s**（官方：每段都重附参考；对比 B #4 的 +2s 漂移点）；是否重演动作、跳、色/亮度跳；**不要把上一段尾帧当图片参考**；
   - 材质转场：找到「接触前、接触中、同体共存、接触后」四时刻；是否只是换景/调色/溶解；
   - 题字：视频模型有没有自己拼字；后期字位置是否压住脸/动势/结果。
4. **结论**：每镜 `pass / fail / unverified`；`unverified` 不算过。**单次成功只写「单次成功」**；同配置至少 2 次通过才写「可复现（探索性 n=2）」；官方口径「character identity: consistent, but not always exactly」。执行 Agent听不见声音 → 音频、口型、方言、语气一律 `unverified`，交用户终验，**不许说没问题**。
5. **记账**：`generation_record.jsonl` 追加一行：段/镜、任务单、回执、尝试序号、耗时、产物路径、失败原因、可用/不可用、**第一漂移时间、身份/细节分开结果**。统计总生成次数与可用次数；安全拦截记 `status/error.code/retryable/block_reasons`。
6. **复评**：若成片改变了分镜/材质链，按 `05-design-rubric.md` 重打分（新版本文件）。
7. **失败图隔离**：任何 FAIL 帧/视频不得进入下一轮参考（官方：冲突 keyframe 可覆盖 sheet；xixihhhh：drifted media cannot become a child source）；只保留已验收合格段作父源。

## 一·补、授权与安全闸门（二期新增）

- 非 `dry_run` 任务单必须有 `authorization = {generation_authorized: true, quote: "<用户原话>", at: "..."}`；没有就**拒收**。装技能、验触发、查配额、改提示词都不是生成授权（翻车 #12）。
- 检查安全拦截：`error.code == content_policy_violation` → `retryable:false` 不重试；如带 `block_reasons` 原样存；原因不明就写不明，**不换号硬冲、不把被拒参考再喂**。
- 官方 `previous_video` 音频复制指令会 `invalid_request`；音轨要后期处理，不在延伸请求里带 audio-copy。

## 二、失败归类（写原因，不写「模型抽风」）

| 类 | 例 | 证据 |
|---|---|---|
| 定义不清 | 提示词缺起止状态、秒数冲突 | 校验器报错 + 文案 |
| 执行偏差 | 模型多出一只手、脸变了 | 抽帧编号 + 时间码 |
| 验证漏检 | 上一步应发现但没有 | 对照检查表 |
| 平台/通道 | 登录态失效、额度不足、排队超时 | 回执 status + 原始返回 |
| 规格不符 | 输出 25fps/时长偏短/无水印要求冲突 | ffprobe 原文 |

平台故障先查日志/代码/实测，查不到写「原因不明」。声称调了接口必须报 HTTP 状态、耗时、原始返回文件路径。

## 三、返修优先级

1. **单镜重抽**（最优先）：只重做失败镜对应的生成段；≤30 秒的一段里若只有一镜坏，先评估官方延伸/单镜重抽的规格是否允许；不允许再与用户确认。
2. **局部修补**：只改冲突的提示词/参考图/关键帧（如换 KF-03 过半帧）。
3. **重剪**：已有可用素材重排，不重新生成。
4. **最后**才重做全片。
- 每次返修只改一个变量（`better-muse` §8：「change ONE variable per retry」），并把该次教训写成永久锚点（`Must keep`）。
- **同失败最多 2 次**。第二次仍失败，停下汇报：卡在哪、试过什么、建议怎么改，等拍板。
- 返修要写：改哪、为什么、凭什么说改对了（证据帧/指标）。

## 四、验收记录（`ledger/acceptance.json`）

```json
{
  "acceptance_version": 1,
  "project_id": "...",
  "records": [
    {
      "segment": "SEG-01", "shot": "SH-03", "task_id": "...", "receipt_id": "...",
      "attempts_total": 1, "usable": 1, "fail_reasons": [],
      "probe": {"duration": 28.0, "fps": 24, "resolution": "1280x720", "audio": true},
      "frames": [".../frames/sh03_start.jpg", "..."],
      "checks": {"face": "n/a", "action": "pass", "camera": "pass", "scene": "pass", "seam": "pass", "material": "pass", "text": "pass", "audio_lipsync": "unverified_by_总控 Agent"},
      "verdict": "pass_with_audio_pending",
      "notes": "音频/旁白语气待用户听"
    }
  ],
  "totals": {"generated": 0, "usable": 0}
}
```
> 一期 dry-run：`generated=0`、`usable=0`、`status="dry_run_no_generation"`（不填虚假成片记录）。

## 五、五级分诊（借 cueshot-review-room-starter 的可见证据原则）

- **Accept**：可交付（仍需用户终审）。
- **MinorFix**：局部可修（后期/题字/音量）。
- **Regenerate**：只重做该段（写明起止秒）。
- **Replan**：分镜/提示词/资产有问题，退回重写。
- **Insufficient evidence**：没看到足够证据 → 不判过，补帧再验。
- 证据只写看见的：「02.1–02.8s 右眉跳变」而不是「感觉假」。


## 六、去 AI 味 / 真实感验收（三期）

> 只对适用路线检查：写实真人/UGC/伪纪录看「瑕疵是否自然、不过度」；微距只查材质真实（**不**强行要求手机缺陷/旧衣）；漫剧只查画风层（纸纹/笔触等）；不把 10 模块硬套所有片。

- **风格 10 项去塑料词**：对照 `14-deai-realism.md` §4 检查；出现「8K/电影级光效/无瑕皮肤/白皙细腻/美颜/电影感调色/绝美大片感/高级质感」等空词 → 打回重写。
- **写实路线**：抽帧看是否有具体的光学/皮肤/旧衣/环境/声场细节（按提示词选的 2–4 条）；**不过度**：没有「室内下雨/满屏脏污/故意丑化」；写「湿」是否只到部位（jacket damp; face/hands dry）而非全环境。
- **微距路线**：看材质细节（纹理不匀/水渍/釉点/自然斑点/蒸汽/接触阴影）；**不把手机前置/对焦拉风箱/旧衣/毛孔硬塞**；「旧/磨损」是否加进农产品 = 待李拍板，未批不得改一期镇远方案。
- **漫剧路线**：看纸纹/线抖/笔触/墨晕/上色不匀等画风细节；不出现写实皮肤/旧衣/手机缺陷；角色身份/服装仍按 `12-face-consistency`。
- **微表情/表演**：按镜抽「动作前 / 动作中 / 反应后」；核提示词写的视线/眨眼/唇/呼吸/手是否可见；检查是否有「思考拍/留白」；没有出现抽象情绪词。**Muse 演技强只是外部实测 C，不作为保证；不通过就重抽该镜，不吹。**
- **声音（官方原句复核）**：
  - 写了 `no speech` 的镜头：听/看是否仍有人声或张嘴说话；发现 → 后期替换音轨或重生成；**总控 Agent 听不见的仍标 `unverified` 交用户终验**。
  - 写了 `no music` 的镜头：是否仍有配乐；发现 → 后期替换/混入纯环境音轨。
  - 有台词：每句是否只说一次、说话人正确、口型对齐（李终验）；音量/音质跨段是否一致（外部实测有 15dB 差，我们只列为检查项，不下结论）。
  - 换说话人/延伸衔接：是否先移除上段音轨；上一段声音有没有串进新人。
- **后期顺序（强制）**：① 保留 720p24fps 原片 → ② 只选合格 take → ③（交付要 1080p 时）FFmpeg Lanczos 1.5× 升频 → ④ 题字/字幕/Logo 只在升频后叠加 → ⑤ 音频/封装。**不得先加字幕再升频**；升频后检查文字边缘/小屏可读；报告实际分辨率 + 是否插值，不称「原生 1080p / 无损」。

## 七、成本 / 留片率（三期，必写进验收）

**必填字段（`ledger/acceptance.json.totals` + `generation_record.jsonl`）**
```json
{
  "totals": {
    "generated": 16, "usable": 16,
    "generated_seconds": 0.0, "usable_seconds": 0.0,
    "keep_rate": null, "cost_actual": 0.0,
    "cost_per_usable_sec": null, "redo_cost": 0.0
  },
  "cost_plan": {
    "budget_cap": 0.0, "expected_keep_rate_range": [0.30, 0.50],
    "max_takes": 2, "stop_loss": 0.0, "approved_by": "用户", "approved_at": null
  }
}
```
- 公式：`keep_rate = usable_seconds / generated_seconds`；`cost_per_usable_sec = cost_actual / usable_seconds`；`redo_cost` 单列。dry-run 时全为 0 / null（不许填假值）。
- **预算纪律**：开工前写 `cost_plan`（上线预算/期望留片率区间/max_takes/stop_loss）；`expected_keep_rate_range` 可参考外部单个案例 30% 做压力情景，**不是承诺**（@Alex_TCTR 244s 成片/807s 生成/30%/$61；C/D 未审计）；本机尚无统计。达 stop_loss 或同失败 2 次 → 停，报用户。
- **消耗纪律**：只用已批准通道；不因博主有 fal 半价/免费号 100 秒说法就去付费、换号、开卡；不用未批准外部模型（Seedance/Kling 等）；生成前必须有 `authorization` 与预算。
- 验收报告必须含：generated_seconds / usable_seconds / keep_rate / cost_actual / cost_per_usable_sec / redo_cost / 失败原因；缺这些不算完整验收。
