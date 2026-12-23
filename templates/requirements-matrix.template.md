# 原始要求对账表模板（ledger/requirements-matrix.json）

> 复制为 `projects/<id>/ledger/requirements-matrix.json`。`source_quote` 必须逐字粘贴用户原始要求，不能只写摘要。任何 must 项被删/改都要有用户原话批准，否则 `validate.py` / `dispatch-ready` 失败。

```json
{
  "schema_version": 1,
  "project_id": "<project-id>",
  "source_quote": "<用户原始要求逐字原文>",
  "requirements": [
    {
      "id": "R1",
      "quote": "<原文中的一条要求，逐字>",
      "must": true,
      "status": "covered",
      "mapped_to": ["first_frame.subject", "video.SEG-01.subject_anchor", "shot:SH-01"],
      "evidence": "<落点证据：哪段/哪镜/哪个资产卡>",
      "beauty_anchor": "<若本项含美女/帅气/颜值/漂亮，必填；否则删除此字段>"
    },
    {
      "id": "R2",
      "quote": "<另一条要求>",
      "must": true,
      "status": "approved_changed",
      "mapped_to": ["..."],
      "evidence": "...",
      "approved_by": "用户",
      "approval_quote": "<用户批准改动/删除的原话>",
      "approved_at": "2026-12-22T19:20:00+08:00"
    }
  ]
}
```

## 核验

- `validate_project`：`discipline_version>=2` 必填；`source_quote` 含「美女/帅气/好看/颜值/漂亮」时，必须有含该词的 `must` 项并带 `beauty_anchor`。
- 任何 `must` 项 `status` 非 `covered` 且无用户批准 → `REJECTED_REQUIREMENT_DROPPED`。
- `task_io.py dispatch-ready` 要求任务单的 `requirements_matrix_sha256` 与本文件原文一致。
