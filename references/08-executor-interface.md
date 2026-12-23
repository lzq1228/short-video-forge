# 08 与执行 Agent的任务单接口协议 v1

## 一、目录约定（建议，已按任务单 §5 落在 `（本地路径已删）`）

```
tasks/                        总控 Agent 写；执行 Agent待取
tasks/archive/                执行 Agent处理后归档（可选）
tasks/manual/<id>/            手动生成包（豆包/元宝等免费通道）
receipts/                     执行 Agent写；总控 Agent 读
receipts/frames/<task_id>/    抽帧（二期真实生成时）
```
- 一单一文件：`<project_id>__<type>__<task_id>__v<NN>.json`（例 `zhenyuan-tianma__image__T-IMG-001__v01.json`）。
- UTF-8、JSON、无 BOM；提示词中的中文原样保留；参考图文件名用 ASCII（`REF-PROP-01__tianma.png`）。
- 任务单写入后 总控 Agent 计算 `prompt_sha256`（对 `prompt` 字符串 UTF-8 编码的 SHA-256）；执行 Agent回执原样带回。哈希不一致 = 这单不执行，退回。

## 二、任务单 schema（`engineering/schemas/task.schema.json`；二期加粗字段为建议新增）

```json
{
  "schema_version": 1,
  "task_id": "T-ZY-TIANMA-IMG-001",
  "project_id": "zhenyuan-tianma",
  "type": "image",
  "priority": 50,
  "prompt": "完整提示词全文（生图 / 视频）",
  "prompt_sha256": "…",
  "params": {"aspect_ratio": "16:9", "resolution": "1k", "n": 1},
  "refs": {"images": [{"id":"@Image1","path":"…","role":"face","used_for":"唯一脸部参考"}], "videos": [], "audios": []},
  "acceptance": ["无文字/水印", "主体完整入画", "…"],
  "needs_confirmation": true,
  "auto": false,
  "gate_refs": ["G2"],
  "dry_run": true,
  "authorization": {"generation_authorized": false, "quote": "", "at": null, "note": "非dry-run必须为true并附用户原话"},
  "created_at": "2026-12-20T16:00:00+08:00",
  "deadline": "2026-12-22T18:00:00+08:00",
  "schedule": {"mode": "immediate", "cron": null, "repeat": null},
  "callback": {"dir": "receipts/", "filename": "T-ZY-TIANMA-IMG-001__receipt.json"},
  "notes": ""
}
```

字段规则：
- `type` ∈ `image | video | edit | audio`。
- `priority` 0–100（越大越先）。
- `params`：
  - image：`aspect_ratio, resolution, n, seed(optional)`；Image 2 参数以当期实际接口为准，不确认的不写死。
  - video：`duration_s 4–30, aspect_ratio, resolution:"720p", fps:24, audio:"native", refs_max:{images:20,videos:5,audios:5}, continuity:"multi_scene_single_request" | "official_extend" | "hard_cut_extension" | "single_shot_retake" | "previs_to_video" | "reference_video_motion"`。
  - edit：`source`、`ops`、`output`；audio：`duration_s`、`format`。
- `refs`：每项 `{ "id":"@Image1", "path":"…", "role":"face|body|first_frame|keyframe|layout|place|prop|style|action|previs", "used_for":"唯一脸部参考" }`；每维只一个胜出资产；`role:"face"` **只能一个**；**不写角色长相描述**；官方要求每个输入在 prompt 里被点名（`Name from @Image1`）并说明用途。
- `needs_confirmation`：默认 `true`；只有用户在 `project.json.automation` 里放开的范围才能 `false`。
- `auto`：默认 `false`；全自动总开关 `automation.enabled=true` 且本任务在 `scope` 才可 `true`。
- `gate_refs`：本任务依赖的关卡（如 `["G2","G3"]`）。关卡未 `approved` 的单，执行 Agent**必须拒收**（返回 `REJECTED_GATE_PENDING`）。
- `dry_run`：一期为 `true`；执行 Agent不得真实调用生成。真实二期由 总控 Agent 改成 `false` 再投。
- **`authorization`（二期新增）**：非 `dry_run` 任务单必须 `generation_authorized:true` + `quote`（用户原话）+ `at`；否则拒收 `REJECTED_AUTHORIZATION_MISSING`。装技能/验触发/改提示词/查额度都不等于授权；`dry_run:true` 可为 false。
- `schedule`：即时任务 `mode:"immediate"`；定时任务由执行 Agent在 Muse 侧建 cron：`{mode:"cron", cron:"0 9 * * *", timezone:"Asia/Shanghai", repeat:3, note:"期望时间与重复规则由 总控 Agent 写，执行 Agent回写 job_id"}`。总控 Agent 不能建 Muse cron。
- `deadline`、`callback` 必填。

## 三、回执 schema（`engineering/schemas/receipt.schema.json`）

```json
{
  "schema_version": 1,
  "receipt_id": "R-…",
  "task_id": "…",
  "prompt_sha256": "…",
  "status": "dry_run_accepted | accepted | rejected | failed | partial | done",
  "executed": false,
  "no_external_calls": true,
  "artifacts": [{"kind":"image","path":"…","sha256":"…"}],
  "attempts": 0,
  "failures": [],
  "metrics": {"http_status": null, "elapsed_ms": 0, "raw_response": null},
  "job": {"muse_job_id": null, "cron_job_id": null},
  "safety": {"error_code": null, "retryable": null, "block_reasons": []},
  "completed_at": "…",
  "message": ""
}
```
- `executed=false` 必须配 `no_external_calls=true`，且 `artifacts` 为空。
- 真实执行失败要带 `metrics.http_status`、`elapsed_ms`、`raw_response` 文件路径。
- **安全拦截（二期新增）**：`status:"failed"`、`safety.error_code:"content_policy_violation"`、`retryable:false`、`block_reasons` 原样；不要换号硬冲；同 prompt 可能一次过一次不过（官方 A1），但 `retryable:false` 不重试。
- 执行 Agent拒收时 `status:"rejected"`，`message` 写原因码：`REJECTED_GATE_PENDING | REJECTED_CONFIRMATION_MISSING | REJECTED_AUTO_NOT_ALLOWED | REJECTED_HASH_MISMATCH | REJECTED_SCHEMA | REJECTED_PAID_NOT_APPROVED | REJECTED_AUTHORIZATION_MISSING`。
- 同失败最多 2 次：`attempts` 超过 2 或 `failures` 达到两条相同原因时，拒绝继续并等用户。
- 身份验收字段建议：`identity_checks:{takes_total, takes_pass, first_drift_s, anchors:{face_shape, eyes, nose, mouth}}`；细节另列 `detail_checks`；不把「单次成功」写成稳定。

## 四、状态机

```
draft → pending_review → [G 关 approved] → queued → executing → done
                                   ↘ rejected_gate
draft → rejected_schema (校验失败，退回 总控 Agent)
executing → failed → (retry ≤2) → executing → done/blocked
dry_run: draft → dry_run_validated → dry_run_receipt(dry_run_accepted) → 台账标记 dry_run
```
- 总控 Agent 只写 `tasks/`，不写 `receipts/`；执行 Agent只写 `receipts/`，不改 `tasks/`。
- 全闭环由 `engineering/task_io.py check --task <path> --receipt <path>` 判定：schema、hash、gate、confirmation、auto、计数、产物存在性（真实模式）。

## 五、定时/全自动开关（默认关）

`project.json`:
```json
{
  "automation": {
    "enabled": false,
    "scope": [],
    "gates_open": [],
    "decided_by": "用户",
    "decided_at": null
  }
}
```
- `enabled=false` 时，任何 `auto:true` 的任务单都是 schema 错误（`AUTO_NOT_ALLOWED`）。
- 开关打开后，只在 `scope` 列出的 `type`/`project`/`gate` 内自动；三关默认仍要点头。
- 定时任务单示例：`schedule.mode:"cron"`，`needs_confirmation` 仍 `true`，`auto` 仍 `false`（打开总开关且 scope 命中才变）。

## 六、dry-run 语义

- `dry_run:true` 的单：执行 Agent做完整 schema 校验 + 关卡/确认/开关检查 + 参考路径存在性检查 + 参数合法性检查 → 返回 `dry_run_accepted` 回执（`executed:false`, `no_external_calls:true`）。
- 一期不生成任何视频/图像、不调用任何外部接口、不消耗任何 Muse 额度。
- dry-run 结果不计入生成次数/可用次数；台账 `generated=0`。

## 七、文件命名

- 项目 id：小写英文/连字符（`zhenyuan-tianma`）。
- 资产：`REF-PROP-01__tianma.png`、`REF-LOC-01__forest-floor.png`、`KF-01__soil-hook.png`。
- 段：`SEG-01`；镜：`SH-01`；任务：`T-<PROJ>-<TYPE>-<NNN>`。


## 2026-12-22 派单硬门（批准后生效）

- 执行 Agent只接收 `task_io.py dispatch-ready` 返回 ready 的任务包；不再接收聊天文字当提示词。否则本单不是合法派单。
- 新项目 `project.json` 要 `discipline_version: 2`，并带 `ledger/requirements-matrix.json`；video 任务带 `first_frame_asset_id`、`first_frame_approved`、G3，且 `requirements_matrix_sha256` 对应当前对账表原文。
- 跳首帧关：只能 `task.authorization.skip_first_frame_approved_by:"用户"` + `skip_first_frame_quote` + `skip_first_frame_at`；不得口头跳过。
- 详见 `15-prompt-density.md` §3–§4。
