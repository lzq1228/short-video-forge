# 资产卡模板（`ledger/assets.json` 里的一个对象）

```json
{
  "id": "PROP-01", "kind": "PROP | CHAR | LOC | COLOR | STORYBOARD", "name": "鲜天麻块茎（完整带泥）",
  "used_for": "REF：SH-01/02/03 主角形体与表皮参考",
  "frame_time_s": null,
  "prompt": {
    "subject": "主体：形态/颜色/表面细节/尺度",
    "composition": "主体在画面左中右、占画面比例、前景/中景/背景、朝向",
    "scale": "真实尺度与景深",
    "leaving_space": "留白在哪、给谁用",
    "style": {"画幅": "", "摄影类型": "", "曝光": "", "色调": "", "饱和度": "", "镜头感": "",
              "背景": "", "光源/阴影": "", "材质": "", "后期": ""},
    "negative": ["文字", "水印", "多余主体", "..."],
    "fact_notes": "事实依据与创意演绎边界"
  },
  "tool_checks": [{"tool": "PoseAtlas", "triggered": false, "note": "为什么未触发"}]
}
```
CHAR 资产另用 `char_role: "face" | "body"`，拆两张：
- face：**仅大头照**，必须含「唯一脸部参考」「严禁复制……脸」；
- body：**无头全身**，不得出现脸/五官。
STORYBOARD 资产必须有 `frame_time_s`；卡片由 `render_prompt.py` 输出到 `assets/<kind>/<id>.md`。
