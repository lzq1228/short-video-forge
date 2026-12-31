# 08 从定稿到实际输入

先核已有任务和回执。实际执行者由当前项目指定，换助手不扩大授权、额度和改稿权。只交提示词、重取旧稿、离线复核时止于文本，不创建生成请求，不要求先装派单服务。

**新环境先分清两件事。** 单独使用本仓库即可完成剧本、资产说明、分镜、提示词和文本审核。下文的工程脚本、字段与回执只适用于本来就接入该系统的项目，均非本包依赖。其他环境按已获准的实际入口验证参数、版本、附件和回执。没有执行入口时交可复制的全文及尚缺的条件，不能虚构派单成功。

## 哪份正文有效

- **独立写稿。** 取已存定稿。新稿可按 [15](15-prompt-density.md) 使用本包脚本或逐行手核。它只处理本地文本。只在文档里看到脚本名，不能报该脚本已部署、已运行或已经拦住错误。
- **已有工程。** 以该工程的实际渲染结果作为送审全文，按原工程要求使用 `render_full_prompt_text`、`validate_project`、`validate_task`、`ledger/density-report.json` 与 `requirements_matrix_sha256`。同一版本不并行维护另一份可编辑提示词。若独立草稿与工程输出不同，先给出差异，回到源文件改正并核受影响的批准，不能临发时再压缩。
- **已接入 task_io 的工程派单。** 沿用原工程唯一入口 `task_io.py dispatch-ready <task.json> --project <dir>`，须实际返回 ready。先按 [01](01-roles-and-gates.md) 核本次授权、预算及各关。默认 `dry_run=true, needs_confirmation=true, auto=false`。只有获准执行才可按原工程切换。缺少必需入口或权限时交已完成文本和具体缺口，不用聊天转发或本包工具绕过。本包不设新的派单途径。

## 接手人要比对实际输入

给助手的版本名、工具说明、验收条款不进模型正文。交接时分开移交原始版本源、该版生成正文、附件清单和授权范围。正文已写全但图未绑定时仍为候选。实际图到齐后按真实顺序更新源与指认，重新渲染，复核改动涉及的批准。使用已定版时直接取对应原文，不能拿工作说明、摘要或上次输入框替代。

先按 [15](15-prompt-density.md) 校正文。提交前由实际执行者从输入框、待发请求或已选文件列表独立取回内容，对照下列三项。交接时若换人、换入口或重试，先核前次任务状态、版本、权限与剩余额度，再比新输入。执行端无法回读时说明证据到哪一步，按原项目决定能否继续，不用同一份文件自比。

遇到长度提示先分清字符、UTF-8 字节或其他单位。只按入口明确的单位核算，项目字符上限另核。单位不明时先核规格或已有报错，不试投、不自行缩写。

## 提交前后各留一份依据

1. 沿用项目的 `tasks/`、`receipts/` 和原有 schema。生成前向用户报实际使用的技能、版本、原片秒数、分段或备选版本、变速和声音处理。指认表按名字绑定完整文件名、顺序和用途。首帧审看记录与实际输入按 [12](12-face-consistency.md) 分开。原工程 `first_frame_asset_id`、`first_frame_approved`、`gate_refs` 和原有例外字段照实核对，不能因未上传首帧就虚报免审。原系统若允许首帧豁免，仍查 `skip_first_frame_approved_by`、`skip_first_frame_quote`、`skip_first_frame_at` 的用户原件与范围。
2. 对同一镜保留最小可追溯记录。列人物卡与分镜版本、G2 实际全文或其受控文件、提交前输入框或请求体里解码后的正文、对应摘要和回执号。逐字比较，包括末句、台词、动作顺序和图片标签。只能取到输入框时只报输入框已核。回执未回显正文就标服务端正文未核，不能用送审稿填空。发现截尾、换图或改词，先停该次提交并列出差异。记录留在获准的项目内，不抄入长期记忆，不保存凭证。
3. 记录 `task_id, project_id, type, prompt_sha256, prompt_meta, params, refs, acceptance, authorization` 和原工程其余字段。回执按原格式保留 `receipt_id, status, executed, no_external_calls, artifacts, attempts, failures, metrics, job, safety, completed_at`。仅离线演练才可记 `executed=false, no_external_calls=true, artifacts=[]`。远程调用失败也记尝试。区分已发送、已接收、已执行和已验收。

## 清单与独立回读

有本地原件时用 [check_input.py](../scripts/check_input.py) 辅助手核。它不会调用平台或修改已存清单。以下文件名是占位示范，换成项目内真实路径。每个 `--ref` 按实际输入次序写槽位与文件。首帧有专用槽位时也写入，审看图不列。确实没有任何附件才用 `--no-refs`。`--seconds` 适用于整秒请求，其他规格手核。额外参数用 `--param` 逐项列出，不传入凭证、链接或私人标识。

```text
python -B -X utf8 scripts/check_input.py --record baseline.json --model MODEL --segment SEG-01 --seconds 8 --param aspect 9:16 --param fps 24 --prompt approved.txt --ref '@Image1' lamp.png
python -B -X utf8 scripts/check_input.py --check baseline.json --lock LOCK --model MODEL --segment SEG-01 --seconds 8 --param aspect 9:16 --param fps 24 --prompt field.txt --ref '@Image1' selected/lamp.png
```

第一行在核准版旁建立清单，摘要单独留在审批记录。第二行用此前的摘要替换 LOCK，输入实取内容。示例适用 PowerShell 或常见 Unix shell。比对退出码 0 仅表示本地所列项相同，2 表示参数或核对失败。未列参数、图文真实对应关系、平台内部缩放与裁切、实际收件、授权和成片都要另核。既有工程继续用自己的调度与校验器。

## 核对待发请求

实际入口能读出最后一步时，优先核该步。保留上一节独立建档的清单和摘要，再取 G2 留存正文的 SHA256。两份摘要从已审记录读取，不能拿新输入重建基准。每个版本包括画幅、帧率、时长、参考位及其他实际参数。核准时把参考位逐一对应到资产原件和批准用途，人工核对构图、景别与场景。脚本只识别文件与参数变化，无法判断一张照片拍的是哪里。

下面展示执行端脱敏导出的字段格式，内容仅作示例。按实际提交顺序排列 refs，包含首帧等专用槽位，无图用空数组。生成参数用字符串，秒数为整数。不要附账号凭证。path 为相对导出目录的文件路径，文件名与原件一致。若入口只有平台附件 ID，先查清 ID 绑定的真实文件，不能用预期文件代替。

```json
{
  "model": "MODEL", "segment": "SEG-01", "seconds": 8,
  "params": {"aspect": "9:16", "fps": "24"},
  "prompt": "此处应由输入端导出完整正文",
  "refs": [{"slot": "@Image1", "path": "selected/lamp.png"}]
}
```

```sh
python -B -X utf8 scripts/guard_request.py --baseline baseline.json --lock LOCK --prompt-lock PROMPT --pending pending.json --max-chars 4000
```

示例的 4000 是项目字符限制。若另有已核的字节上限，再传 `--max-bytes`。退出 2 或其他异常都停止该次提交，列出差异，回到实际输入修正。退出 0 只说明本次导出与留存版本一致。输入有任何变动或重试，重新取数。不能导出的界面按原有手核流程，核到哪一步写到哪一步。项目要求自动校验时不得以手核替代。

**已获准的可编程入口**可在最终发送前导入 [guard_request.py](../scripts/guard_request.py)。从实际调用参数构建 `Request`，按序传入 `Attachment(slot, name, data)`，其中 `data` 是将要上传的原始 bytes。调用 `checked = verify(request, frozen, lock, prompt_lock, max_chars=limit)`，`frozen` 为已审清单的原始字节。异常时停止，不回退到未核请求。原适配器仅消费 `checked` 中的不可变文本、参数及附件字节，不再按路径重读或改写。原授权和收件核对仍然有效。脚本不会安装平台钩子或接管其他入口。
