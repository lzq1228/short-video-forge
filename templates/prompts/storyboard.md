# 秒级分镜模板（`ledger/storyboard.json`）

```json
{
  "schema_version": 1, "project_id": "<id>", "version": 1,
  "route": "micro-material-transition | culture-tourism | comic-drama | generic-brand-product",
  "primary_type": "A 微距动画 / 材质转场片",
  "total_duration_s": 28.0, "fps": 24, "aspect_ratio": "16:9（提案）",
  "segment_plan": [{"segment": "SEG-01", "start": 0.0, "end": 28.0, "reason": "≤30s 不拆段"}],
  "material_chain": [
    {"step": "靠近", "shot": "SH-01", "old_material": "", "new_material": "", "touch": "",
     "overlap_state": "", "next_action": "", "frame": "KF-01"},
    {"step": "触发", "shot": "SH-02", "old_material": "", "new_material": "", "touch": "",
     "overlap_state": "", "next_action": "", "frame": ""},
    {"step": "过半", "shot": "SH-03", "old_material": "", "new_material": "", "touch": "",
     "overlap_state": "", "next_action": "", "frame": "KF-02"},
    {"step": "接走", "shot": "SH-04", "old_material": "", "new_material": "", "touch": "",
     "overlap_state": "", "next_action": "", "frame": "KF-03"}
  ],
  "shots": [
    {"id": "SH-01", "start": 0.0, "end": 3.0, "label": "钩子",
     "start_state": "", "action": "", "camera_focus": "", "end_state": "", "sound": "",
     "vo_line": "", "transition_out": "same_scene_continue", "nail_frame": "KF-01"}
  ]
}
```
检查：`next.start==prev.end`；`sum=duration`；每镜五件套非空；四步链齐全；KF 存在于 `assets.json` 的 STORYBOARD 卡。
