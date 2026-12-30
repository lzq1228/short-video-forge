# 08 从定稿到实际输入

先核已有任务和回执。实际执行者由当前项目指定，换助手不扩大授权、额度和改稿权。只交提示词、重取旧稿、离线复核时止于文本，不创建生成请求，不要求先装派单服务。

**新环境先分清两件事。** 单独使用本仓库即可完成剧本、资产说明、分镜、提示词和文本审核。下文的工程脚本、字段与回执只适用于本来就接入该系统的项目，均非本包依赖。其他环境按已获准的实际入口验证参数、版本、附件和回执。没有执行入口时交可复制的全文及尚缺的条件，不能虚构派单成功。

## 哪份正文有效

- **独立写稿。** 取已存定稿。新稿可按 [15](15-prompt-density.md) 使用本包脚本或逐行手核。它只处理本地文本。只在文档里看到脚本名，不能报该脚本已部署、已运行或已经拦住错误。
- **已有工程。** 以该工程的实际渲染结果作为送审全文，按原工程要求使用 `render_full_prompt_text`、`validate_project`、`validate_task`、`ledger/density-report.json` 与 `requirements_matrix_sha256`。同一版本不并行维护另一份可编辑提示词。若独立草稿与工程输出不同，先给出差异，回到源文件改正并核受影响的批准，不能临发时再压缩。
- **已接入 task_io 的工程派单。** 沿用原工程唯一入口 `task_io.py dispatch-ready <task.json> --project <dir>`，须实际返回 ready。先按 [01](01-roles-and-gates.md) 核本次授权、预算及各关。默认 `dry_run=true, needs_confirmation=true, auto=false`。只有获准执行才可按原工程切换。缺少必需入口或权限时交已完成文本和具体缺口，不用聊天转发或本包工具绕过。本包不设新的派单途径。

## 提交前后各留一份依据

1. 沿用项目的 `tasks/`、`receipts/` 和原有 schema。生成前向用户报实际使用的技能、版本、原片秒数、分段或备选版本、变速和声音处理。指认表按名字绑定完整文件名、顺序和用途。首帧审看记录与实际输入按 [12](12-face-consistency.md) 分开。原工程 `first_frame_asset_id`、`first_frame_approved`、`gate_refs` 和原有例外字段照实核对，不能因未上传首帧就虚报免审。原系统若允许首帧豁免，仍查 `skip_first_frame_approved_by`、`skip_first_frame_quote`、`skip_first_frame_at` 的用户原件与范围。
2. 对同一镜保留最小可追溯记录。列人物卡与分镜版本、G2 实际全文或其受控文件、提交前输入框或请求体里解码后的正文、对应摘要和回执号。逐字比较，包括末句、台词、动作顺序和图片标签。只能取到输入框时只报输入框已核。回执未回显正文就标服务端正文未核，不能用送审稿填空。发现截尾、换图或改词，先停该次提交并列出差异。记录留在获准的项目内，不抄入长期记忆，不保存凭证。
3. 记录 `task_id, project_id, type, prompt_sha256, prompt_meta, params, refs, acceptance, authorization` 和原工程其余字段。回执按原格式保留 `receipt_id, status, executed, no_external_calls, artifacts, attempts, failures, metrics, job, safety, completed_at`。仅离线演练才可记 `executed=false, no_external_calls=true, artifacts=[]`。远程调用失败也记尝试。区分已发送、已接收、已执行和已验收。
