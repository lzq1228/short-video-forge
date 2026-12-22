# 项目目录模板（short-video-forge）

`engineering/new_project.py --id <id> --title <片名> --out <dir>` 生成以下结构：

```
<project-id>/
  project.json                 # 单一事实源：元数据/规格/声路/关卡/自动开关/tool_checks
  scripts/
    script-candidate.md        # 剧本定稿候选（templates/prompts/script.md 填）
  ledger/
    assets.json                # 资产清单事实源（14 张卡在本次示例）
    storyboard.json            # 秒级分镜 + material_chain
    prompts/
      SEG-01.json              # 视频提示词结构化事实源（验证对象）
      SEG-01.md                # 由 render_prompt.py 渲染，不手改
    sources.md                 # 事实来源（URL + 原文短引 + 日期）
    decisions.json             # 待用户拍板清单
    onscreen_text.md           # 题字稿（与 SEG-01.json onscreen_text 对应）
    acceptance.json            # 验收记录（dry_run 时 generated=0）
    generation_record.jsonl    # 只追加；dry-run 行 counted=false
  scores/
    design-score.json          # 只填 level+evidence；权重来自 rubric
    design-score.result.json   # design_score.py --write-result 生成
  assets/
    CHAR/ LOC/ PROP/ COLOR/ STORYBOARD/   # 一卡一文件 <ID>.md（由 assets.json 渲染）
```

## 命名

- `CHAR-01-FACE.md` / `CHAR-01-BODY.md`（定妆拆两张）
- `LOC-01.md`、`PROP-01.md`、`COLOR-01.md`
- `KF-01.md`（STORYBOARD 关键帧，单独归档，不冒充参考卡）
- 视频段 `SEG-01`；镜 `SH-01…`；任务 `T-<PROJ>-<TYPE>-<NNN>`

## 五步流程

1. 填 `scripts/script-candidate.md` → 校验/人工 G1
2. 填 `ledger/assets.json` + `ledger/storyboard.json` + `ledger/prompts/SEG-01.json` → `render_prompt.py --project <dir>` → `validate.py --project <dir>` → `design_score.py --sheet scores/design-score.json --write-result --verify` → G2
3. `run_dryrun.py` 生成 tasks + mock 回执验证闭环（不生成）
4. 用户点头后，把对应任务 `dry_run=false` 投执行 Agent；G3 首帧 → 视频
5. 回执归档、抽帧验收、复评、FBP 归档

> 每个剧本单独一个文件夹，不共用资产卡、不跨项目引用。
