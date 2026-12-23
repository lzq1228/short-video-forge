# 15 提示词密度 / 原始要求对账 / 工程兜底（2026-12-22 批准）

> 起因：2026-12-22 圣诞拆礼物视频，执行 Agent把给用户看的 600 字摘要当生成提示词，出现**丢「美女」、无风格 10 项块、跳 P3 首帧关、纯文生视频现抽脸**。用户把提示词主控交 总控 Agent；本文件把当天批准的六项决策落成可执行规范。
> 证据/决策来源：`（本地路径已删） Agent-decision-archive-20261222\总控 Agent决策方案-提示词密度与锁脸-20261222.md`。本文件只标准化、不改变任何已批准的红线（不付费、不绑卡、生成前点头）。

## 1. 密度下限怎么写：三层门，不写字数军令状

**不要**设一个跨路线通用“必须 X 字/必须 0.1 秒每个动作”的硬指标。**要写**下面三层：

### L1 结构硬门（缺一即失败；`validate.py` 已检查的沿用）
- 风格 10 项全填：画幅、摄影类型、曝光、色调、饱和度、镜头感、背景、光源/阴影、材质、后期；
- 每镜五件套：`start_state / action / camera_focus / end_state / sound`；镜头 `start/end` 到 0.1 秒、连续、无零时长、总和=时长；
- `acceptance` ≥3 条；`requirements_matrix` 必须存在且必须项全部 `covered`（见 §3）；
- 不允许把「她开心地拆礼物」这种三拍概要当生成提示词；**摘要 ≠ 生成提示词**。

### L2 因果硬门（按适用性）
- 只要有「人/手/物体真的在动」的镜头，必须写出：
  **谁支撑/重心在哪 → 哪个部位先行（视线/肩/胯/手） → 惯性/衣摆/头发/道具如何滞后或回弹 → 结束状态**；
  不适用（纯静态/纯微距）写「无（静态）」。
- 关键接触点、转折点写到 **0.1 秒**（如「2.03 秒双掌相擦」「9.08 秒鞋跟点地」）；普通慢动作可用 0.3–0.5 秒锚点，**不要求每一句都 0.1 秒**。
- 有头部参考图时，**只指认不描写五官**（`12-face-consistency`）；动作/表情/声音/时间等参考图里没有的信息必须写。
- 参考 GPT 的**因果句法**（重心/支撑/视线先行/惯性/回弹），不照抄它的「详细脸五官 + 60fps + 纯文生视频」。GPT 例子是动画/手势舞的写法；Muse 是 24fps 且本项目走参考图/首帧优先。

### L3 密度报告（先 warning / 红黄灯，实测校准后再考虑是否升级）
`engineering/render_prompt.py --project ...` 会生成 `ledger/density-report.json`，并计算：

| 指标 | 说明 |
|---|---|
| `chars` | 渲染后**完整生成提示词**的非空白字符数（含主体/风格/参考/分镜/声音/题字等；不是给李看的摘要） |
| `chars_per_10s` | `chars / duration_s × 10` |
| `shots` / `time_anchor_tokens` | 镜数；文本中的秒级时间锚点数量 |
| `causal_missing_shots` | 每一镜按「支撑/重心、视线、惯性/衣摆/发丝、接触」关键词检查为空的镜号（只作警告，需人读判断是否适用） |
| `level` | `green` / `yellow` / `red` / `not_applicable` / `unknown` |

**初值（仅对写实真人/文戏/动作，且非微距路线；待实际试跑校准）**
- `chars_per_10s < 800` → **red**；`800–1,199` → **yellow**；否则 green。
- `primary_type` 含「微距」/`route` 含 `micro` → `not_applicable`（微距只看 L1/L2 与材质链，不套字数）。
- 红灯需重写，或在 `project.json.density_waiver` 写用户原话/时间/理由豁免（`by/quote/at`）；黄灯允许但需在交付里解释为何短。

> 阈值不是文学标准，只是「有没有像圣诞视频那样把 600 字摘要丢进去」的报警器。先跑一次真实项目后按证据再调。

## 2. 2026-12-22 事件 → 规则修正

- 圣诞版：约 600 字、2–3 秒一段、**无风格 10 项**；失败点不是「字少」本身，而是**缺结构、丢硬要求（美女）、跳过首帧关、没走工程校验**。
- **去 AI 味 ≠ 去美女**：真实皮肤纹理/毛孔/轻微油光/眼线晕开与「东亚中国美女」的颜值方向**并存**；首帧生图必须写 `beauty_anchor`。有参考图后仍只指认、不描写五官。
- `14-deai-realism.md` 的「每 4–7 秒一段」只是**表演节拍/台词段**，不是细节密度上限；节拍内部仍要写 0.1–0.5 秒关键动作/因果锚点。

## 3. `requirements_matrix`：原始要求逐条对账（硬要求）

新项目（`project.json.discipline_version>=2`）：`ledger/requirements-matrix.json` 必填；旧版项目（v1，如镇远一期）可继续 dry-run，但真实派单 `task_io.py dispatch-ready` 仍必须有本矩阵。

```json
{
  "schema_version": 1,
  "project_id": "my-film",
  "source_quote": "把用户原始要求逐字粘贴；不许只写摘要",
  "requirements": [
    {
      "id": "R1",
      "quote": "原文逐字（例如：东亚中国美女）",
      "must": true,
      "status": "covered",
      "mapped_to": ["first_frame.subject", "video.SEG-01.subject_anchor"],
      "evidence": "首帧 prompt 的 beauty_anchor；SEG-01 只指认不改脸",
      "beauty_anchor": "清冷明艳东亚成年美女，五官立体柔和、眼睛清亮、鼻梁挺、唇形饱满；皮肤真实有毛孔和轻微油光但整体精致"
    }
  ]
}
```
- 字段：`id, quote, must, status(covered|approved_changed|dropped), mapped_to[], evidence`；若 status 为 `approved_changed`/`dropped`，必须写 `approved_by:"用户"`, `approval_quote`, `approved_at`；否则校验失败 `REJECTED_REQUIREMENT_DROPPED`。
- **`source_quote` 里出现「美女/帅气/好看/颜值/漂亮」→ requirements 必须有包含该词的 must 项；该 must 项 `status=covered|approved_changed` 时必须有非空 `beauty_anchor`。** 静默丢「美女」= 失败。
- 覆盖到的 hard 项要指到具体落点（prompt 字段/镜号/资产 id），不能只写「已考虑」。
- 交付前把对账表随任务单/README 打出；**只报告「删了什么、为什么、李是否批」**，不许静默删。

## 4. 工程闸门（已写入 `svf_core.py` / `task_io.py` / `render_prompt.py`）

1. **`validate_project`**：`discipline_version>=2` → 必须有 `ledger/requirements-matrix.json`；校验上述规则与 beauty_anchor；对每个 video prompt 计算密度报告；red 无豁免 → error；yellow/causal 缺失 → warn。
2. **`render_prompt.py --project`**：渲染视频/资产卡的同时写 `ledger/density-report.json`。
3. **`validate_task`**：video 任务必须有 `first_frame_asset_id`、`first_frame_approved`、`gate_refs` 含 `G3`；`dry_run=false` 且未获批且无李原话豁免 → `REJECTED_FIRST_FRAME_MISSING`；跳关豁免只能在 `task.authorization` 写 `skip_first_frame_approved_by:"用户"+skip_first_frame_quote+skip_first_frame_at`。
4. **`task_io.py dispatch-ready <task.json> --project <dir>`**：唯一派单入口。必须非 `dry_run`、任务过校验、`requirements-matrix.json` 存在且 `task.requirements_matrix_sha256` 匹配、首帧/G3/authorization 通过；打印/写 `ready` JSON。执行 Agent/并行账号不得接收绕过此命令的聊天文字提示词。

> 生成任务包还应带：`requirements_matrix_sha256`（`sha256_text(requirements-matrix.json 原文)`）、`prompt_meta`（renderer/template_version）；模板由 `render_full_prompt_text` 生成，不手改 `.md`。

## 5. 快速自检
- [ ] `ledger/requirements-matrix.json`：`source_quote` 是原文；每项有落点；没有静默删；`beauty_anchor` 在。
- [ ] 渲染稿 L1 全绿；L2 因果链写到关键 0.1 秒；`density-report.json` 不是 red（或已有李豁免）。
- [ ] video 任务有 `first_frame_asset_id/first_frame_approved/G3`；首帧李已确认。
- [ ] 只有 `task_io dispatch-ready` 返回 `ready` 才派单；回执带 `task_id/prompt_sha256`。
- [ ] 台词口型/声音仍由李终验；总控 Agent 不声称没问题。

## 交提示词前硬门（2026-12-23 用户定，治「总写简单提示词」）

根源：把给用户看的分镜摘要当生成提示词交；怕超工具字数上限先自我限长。两条都废止。

交付任何视频生成提示词前，逐项自查并在交付里报数：
1. 案例对位：写明照哪个案例/教学的框架（参考指认、风格块、逐镜结构、声音、验收各对位哪一处），对不上不交。
2. 风格 10 项齐全；逐镜五件套（起始状态→动作因果→机位焦点→结束状态→同步声音），秒数到 0.1。
3. 字数：报全文字符数；工具上限内（现 4000 字）尽量写满密度，不许以「怕超限」为由写薄；超限先自己压重复段，不许让生成方乱压。
4. 摘要与生成提示词分开：摘要只给人看，生成提示词单独成文、全文交付，不许拿摘要充数。
