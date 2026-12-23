---
name: short-video-forge
version: 1.1.0-phase3
status: 三期「去 AI 味」修订版（2026-12-21 已合并本地并同步云端，现行生效）
description: "AI 短片总控产线（Short Video Forge / 短片工坊）。用于从选题到交付制作 4–30 秒短片及可伸缩长片，并先分类型再走路线：AI 微距动画（用户说「做微距动画」即用万物入画流程）、AI 漫剧、AI 短剧、文旅宣传片、品牌/产品宣传片、口播纪实；也用于改文案、写生图提示词、写秒级分镜、写视频提示词、做设计分评审、抽帧验收与返修决策。用户说「做微距动画」「万物入画」「微距材质转场」「文旅短片」「漫剧」「短剧」「宣传片」「AI 短视频」「镇远大赛」「分镜」「提示词重写」「设计分」时使用。不用于：纯知识问答、只查资料不制作、无关单张静态图、只改视频平台设置。装好只验触发，未明确说生成/测试不得自行生成。"
---

# 短片工坊 · Short Video Forge

> **二期修订版（经用户 2026-12-20 19:24 原话「批准合并二期修订到新技能」批准，已合并进本技能）。** 主要变化：补 Meta Muse Video 2 官方口径（A 级）；锁脸改为「唯一身份权威」；同场连续改用 `previous_video` 官方延伸、不再把尾帧当图片首帧；空间锁定改用 3D previs/关键帧按需；新增用户授权闸门。**C-1 已生效：自本版起按官方分档，>30s 用 20–30s 开头 + 8–10s 延伸，取代 2026-12-19「>30s 优先多场景一次请求」口径。** 详见 `phase2-审查/04-short-video-forge修订diff建议.md`。
>
> 这是视频 / 漫剧 / 微距 / 文旅短片的**唯一总控入口**。旧技能不删除，但路由降为「参考资料」，退役清单见 `references/09-legacy-disposition.md`，等用户批准后在 DSH 侧移除旧触发。
> 权威工程目录：`（本地路径已删）`。本文件是流程宪法；字段级规范在 `references/`，可复制骨架在 `templates/`。
> 二期新增参考：`references/12-face-consistency.md`（身份权威/锁脸分层）、`references/13-spatial-blocking.md`（空间锁定分场景）、`references/02-外部方法与官方口径对照.md` 见 `phase2-审查/02`。
>
> **三期去 AI 味修订版（2026-12-21 已合并，现行生效）。** 新增 `references/14-deai-realism.md`（官方 7 条核对、写实/微距/漫剧三路线造瑕疵、风格 10 项去塑料词、微表情、no speech/no music、升频字幕顺序、成本留片率）。核心：**负面词长清单移出默认提示词；三处锁脸词不再默认；10 项风格保留但去塑料词；微距是否加旧/磨损待李拍板。**

## 0. 先分类型，再判场景

- **第一步先分类型**（`references/10-route-selection.md`）：A 微距动画/材质转场 ｜ B AI 漫剧 ｜ C AI 短剧 ｜ D 文旅宣传片 ｜ E 品牌/产品宣传片 ｜ F 口播/纪实。一句话区别：微距看“物怎么变”，漫剧看“画出来的人演故事”，短剧看“真人感的人追下一集”，文旅看“这地方为什么值得来”，产品看“为什么值得买”，口播看“一个人说明白”。**微距/水墨只是手法，不是类型**；混合题按主目标裁一个主类型，手法只借用。
- 用户说「**做微距动画**」→ 主类型 A，继承**万物入画**方法论（材质四步/结局倒推/先做最难转场段）；只说这个词不等于批准生成，仍走三关。
- **安装/升级/验触发不生成**：只说“装好了/测试能不能用”只验证文件与触发；用户明确说“生成/测试”才可投生成（曾因自作主张生成 15s 测试片浪费额度的教训）。
- 用户只问知识、只改字幕、只看报价、只出分镜 → 只做被点名的那一段，**不启动生成**。
- 全新项目：先做 P0 规格闸门 → P1 三案 → P2 定稿 → P3 首帧 → P4 生成。任何一步不跳关。
- 已有片子：先看片、定位故障段，**单镜重抽优先**，不整片重来（见 `references/07-acceptance-retake.md`）。
- 先跑**最难的那一段**（微距的「过半」材质转场 / 短剧冲突戏 / 漫剧锁脸定妆），满意后才做其余，不一上来跑全片。
- 用户明确说「直接生成 / 开全自动」时，也只在 `project.json.automation.enabled=true` 且 `scope` 覆盖该任务的范围内免逐单确认；**三关（剧本 / 分镜提示词 / 首帧）默认仍要点头**，除非他逐关点名放开。
- 镜头语言可借央视/优秀作品**语法**（`references/11-reference-shot-bank.md`：舌尖的微距纹理、航拍中国的慢浏览与穿越门洞、我在故宫修文物的手部特写、非遗里的中国的景别阶梯、春晚公益广告的动作隐喻），只借结构不搬画面/文案/音乐，引用带出处。

## 1. 五条不可越过的红线（所有阶段生效）

1. **免费红线**：付费、绑卡、开结算 → 立即停，等用户拍板。生成只走 Muse Image 2 / Muse Video 2；豆包、元宝只用免费额度；百炼只用新人免费额度，用完即停。Renoise MCP（原版的 HappyWan / 可灵 / MAGI-2）不调用。
2. **生成前确认**：默认必须先看到「分镜表 + 每段完整提示词」并获点头；生图前看「资产清单 + 每张生图提示词 + 首帧」；任务单带 `needs_confirmation` 字段，全自动未授权时一律 `true`。
3. **不猜规格**：赛事时长、画幅、分辨率、评分细则以《竞赛规程》/报名群资料为准。未拿到前只能写「提案默认值，待校准」，不得当赛事要求写进交付。技术参数未知时按可裁可扩设计（核心段 ≤30 秒，片头片尾可拆）。
4. **不编事实**：镇远专名、习俗、产品功效、历史典故、产业数字先查证并登记来源；查不到就写生活动作和原创祝愿。不编「某年某月某位名人」式典故。功效只写传统/食用/风味，不做医疗承诺。
5. **不把预案说成已生成**：dry-run、手动包、测试片都不叫成片。失败如实记次数与原因；同失败最多试 2 次，还不成停下汇报。
6. **用户授权闸门**：非 `dry_run` 任务单必须在 `authorization` 写明用户本次「生成/测试」的原话引用与时间；没有原话一律阻断。装技能、验触发、查额度、改提示词都不等于授权生成（翻车 #12）。
7. **不承诺锁脸**：Meta 官方口径「references keep a character consistent, but not always exactly」；一次成功只写「单次成功」；至少同配置 2 次通过才写「可复现（探索性）」。

> **官方参考权威**（Meta Video 2 prompting guide）：每个输入用 `@ImageN/@VideoN/@AudioN` 并说明用途；**图片压过矛盾文字**；冲突的关键帧可以覆盖角色 sheet；先修冲突图，不要用文字调和。每维只留一个胜出资产（见 `references/12-face-consistency.md`）。

## 2. 七个角色（可兼任，不许缺位）

| SOP 角色 | 本项目角色 | 唯一职责 | 交付物（验收看这个） |
|---|---|---|---|
| 产 | 总控 / 制片 | 需求、规格闸门、优先级、验收口径 | `project.json`、待拍板清单、`acceptance.json` |
| 设 | 设计评审 | 视觉定调、设计分、复评 | `scores/design-score.json`、评审意见 |
| C | 结构工程师 | 资产卡、提示词工程、接口与脚本 | `assets/`、`ledger/prompts/`、`engineering/` |
| 运 | 生成调度 | 任务单、投递执行 Agent、回执归档 | `tasks/*.json`、`receipts/*.json` |
| 测 | 验收员 | 校验脚本、抽帧、复评、接地核查 | `dryrun/`、`ledger/acceptance.json` |
| 审 | 审计 | 红线、事实来源、复用/版权、独立性 | `audit/`、`sources.md`、否决项 |
| 文 | 文档 | 台账、版本、驾驶舱入账申请 | `ledger/`、`cockpit/驾驶舱入账申请.md` |

每份交付汇报三件事：**改了什么 / 依据是什么 / 怎么验**。开工先读 `project.json` 与 `ledger/` 最新版本，不许凭旧印象。

## 3. 阶段与关卡

| 阶段 | 做什么 | 输出（单一事实源） | 关卡 |
|---|---|---|---|
| P0 规格闸 | 读任务单/规程，登记已知与未知规格；定画幅、时长、平台、语言口音、声音路线 | `project.json`（`spec`、`decisions`） | G0：规格未知项列清即可开工，不得填猜值 |
| P1 选题与剧本 | 3 案对比（每案一句话故事/核心意象/材质链/拿分点）；推荐 1 案；剧本定稿候选 | `cases/`、`scripts/script-candidate.md` | **G1 剧本**：用户点头才进 P2 |
| P2 资产与分镜 | 风格块、色彩脚本、资产卡（CHAR/LOC/PROP/COLOR/STORYBOARD）、秒级分镜、每段视频提示词全文、设计分自评 | `assets/`、`ledger/storyboard.json`、`ledger/prompts/`、`scores/` | **G2 分镜 + 提示词**：校验脚本通过 + 用户点头 |
| P3 首帧 | 出任务单（image）→ 执行 Agent生成 → 抽帧 → 首帧确认 | `tasks/`、`receipts/`、`assets/STORYBOARD/` | **G3 首帧**：点头后才出 video 任务单 |
| P4 生成 | 出 video 任务单（含参数、参考、验收标准）→ 执行 Agent执行 → 回执 | `ledger/generation_record.jsonl` | 每段生成即抽帧，不攒到最后 |
| P5 验收与返修 | 逐段抽帧自查、设计分复评、失败归类、最多 2 次、剪辑与题字后期 | `ledger/acceptance.json` | 执行 Agent听不见音频，口型/音质交用户终验 |
| P6 交付 | 投稿包、说明、免责声明、驾驶舱入账 | `outputs/`、`cockpit/` | 发送/投稿前用户确认 |

> 四阶段研发 SOP 在本项目的映射：阶段一立项 = P0+P1（PRD=项目卡片/剧本）；阶段二架构基建 = 工程与接口、资产风格（架构=技能+校验+台账）；阶段三受控交付 = P2–P5（每段 FBP 闭环）；阶段四文档同步 = 台账与驾驶舱入账。关卡只有用户能点。

## 4. 每步输入 → 输出格式（速查）

- **剧本定稿候选**：见 `templates/script.md`。必须含：一句话故事、核心意象、材质链四步、旁白逐句（带起止秒）、无旁白时的画面叙事、题字与留白、事实来源、AI 味自检。剧本行文纪律见 `references/02-script-copywriting.md`。
- **资产清单**：`assets/` 下每张卡一份 `.md` + 机器可读 `ledger/assets.json`。编号 `CHAR-01 / LOC-01 / PROP-01 / COLOR-01 / STORYBOARD-KF-01`。一张卡一个文件；帧图单独归档不冒充参考卡。每张卡必须有一段「生图提示词全文」+ 风格块 10 项。模板见 `templates/prompts/image-prompt.template.md`。
- **秒级分镜**：`ledger/storyboard.json`（`shots[]`）与 `ledger/prompts/*.json`。每镜五件套：**起始可见状态 → 动作与阻力 → 镜头与焦点 → 结束可见状态 → 同步声音**。秒数到 0.1 秒，全片无缝无叠，`sum(shots)=segment.duration`。模板见 `references/06-storyboard-format.md`。
- **视频提示词全文**：每个生成段一份（`ledger/prompts/SEG-01.json` + 渲染的 `SEG-01.md`）。必须含：参数块、风格设计 10 项、参考指认、逐秒分镜、声音设计、题字与留白、负面词。模板与字段见 `references/03-prompt-spec.md`，四类路线骨架见 `templates/route-notes/`。
- **设计分**：`scores/design-score.json` 按 `references/05-design-rubric.md` 打分，脚本复算；同一输入两次结果必须一致；评审证据必须带原文/画面定位。
- **验收记录**：`ledger/acceptance.json` 逐镜列：生成次数、可用次数、失败原因、抽帧文件、检查项 pass/fail、复评分数、是否返修。
- **生成记录**：`ledger/generation_record.jsonl` 只追加，一行一次请求/回执。

## 5. 工具触发表（有工具必须用，不靠记忆）

| 场景 | 必须用 | 输入 | 输出 | 不用条件 |
|---|---|---|---|---|
| 生角色 / 服饰 / 定妆 | **PoseAtlas**（先查姿势与服装参考，再出资产卡） | 角色设定、时代、姿势、服装关键词 | 参考姿态/服饰候选 → CHAR 卡 | 纯产品微距、无人物；或上游已给合规定稿参考卡 |
| 参考片拆解、复杂混剪、镜头归类 | **rea-video** | 参考片/片段/竞品链接 | 时间码、镜头表、结构/节奏结论 | 只需单点文案、无视频参考；纯知识问答 |
| 从图反推/拆解提示词（风格、镜头、材质） | **get-prompt-from-image** | 图片/成片帧 | 结构化提示词要素、反推结果 | 已有原始提示词且经核实；无图可依 |
| 微距材质转场设计、同一物体材质变化 | **ink-in-motion 的参考方法论**（只借 `material.md`/`camera.md` 等写法，不调用其 Renoise 通道） | 物件触点、材质、动作 | 靠近→触发→过半→接走四步链 | 无变身、普通换景、禁改材质 |
| 声音/配乐/拟音设计 | **sound-studio / audio-design** | 节拍表、情绪、时长、参考 | 声音清单、混音/拟音方案 | 纯静音、已有成片声轨且合格；**不得替你调用收费模型** |
| UI 动效/图形节奏参考 | **motion-design** | 节拍、界面元素 | 节奏/缓动表（仅借鉴） | 实拍/微距叙事片不需要动画原则时 |
| 图表/信息图/插画 | **guizang-material-illustration** | 数据、主题 | 插画/图表提示词 | 非信息图、纯产品实拍风 |
| 生成任务 | **执行 Agent Muse（主）/ 豆包·元宝免费（备选）** | `tasks/*.json` | `receipts/*.json` + 文件路径 | 未过三关确认、无预算确认、无任务单 |
| 剪辑与后期 | 剪映 MCP（可选）/ ffmpeg | 片源、题字稿、时间线 | 成片、抽帧 | 无成片/只审方案 |

> 工具触发细则与证据出处：`references/04-tool-routing.md`。**生图前必做 PoseAtlas 检查并写进资产清单的 `tool_checks` 字段**；参考片/混剪必走 rea-video；反推必走 get-prompt-from-image。没有工具也要在交付里写明「工具不可用/未触发原因」，不许装作没看见。

## 6. 提示词硬规范（按用户历次拍板）

- **风格设计 10 项必填**（缺一项即校验失败）：画幅、摄影类型、曝光、色调、饱和度、镜头感、背景、光源/阴影、材质、后期。禁止只写「写实 / 高级 / 氛围感」；**三期新增「去塑料词」**：禁止把 8K/电影级光效/无瑕皮肤/美颜/电影感调色/绝美大片感 等空词当风格设计；每项改写成物理可拍词（写实/微距/漫剧三路线改写表见 `references/14-deai-realism.md` §4）。字段定义与范例见 `references/03-prompt-spec.md`。
- **Video 2 参数**：单段 4–30 秒；720p（唯一值）；24fps；原生同步音频；参考上限 20 图 / 5 视频 / 5 音频（input video 每段 4–30s，合计≤30s，必须 24fps、匹配输出尺寸、无旋转）。
- **分段规则（二期按官方 A2 §9，已按用户 2026-12-20 19:24 批准生效；**取代 2026-12-19「>30s 优先多场景一次请求」口径**）**：≤12s 一 take；约 13–29s 无对白可一镜；约 13–29s 有对白一镜后修后半；约 30s 一镜；**>30s 用 20–30s 开头 + 8–10s 官方延伸**。**Quick-cut 多镜头**可一条请求内多镜：约 1.5s/镜、建议 ≤16 镜；更密/更长的分多请求。官方说约 10s 是质量与遵循度甜点；长单镜对多拍点脚本会漏拍/加切点/重排。手动硬拆仍只留四种理由（单镜重抽/配音先行/拼接验收不过/参考视频超 30 秒）；**官方 `previous_video` 延伸不算手动拆段**。
- **衔接规则（二期改写，已生效）**：同场连续用 **`previous_video` 官方延伸**，每段重附脸部/角色参考；**不要把上一段尾帧当 `@Image` 图片参考**（官方：a last frame carries one still picture；延伸到的是整段上下文）。切场：想带角色/声音上下文 → 延伸开头写 `Hard cut to …`；想完全干净换景/换人 → 新请求 + 新场景/角色参考。`@Video` 标签只给 `reference_videos`，`previous_video` 在提示词里叫「the previous video」。输出只有新片段，后期自己拼。
- **有参考图时人物只指认不描写，定妆表整图喂、不拆（2026-12-23 用户定）**：多角度定妆表/角色卡整张作 `@Image1` 喂入（官方推荐 character sheet；RINO 三十二宫格、人物视觉数据库教学均为整图/整套喂）。拆脸部近景+无头全身是旧模型时代方法，**废止，不再当标准**，跟 总控 Agent 说时也不许拿旧方法压新方法。角色用 `Name from @ImageN` 声明，复刻时写明严禁复制参考视频中人物的脸。定妆表里的服装即视频服装，换装先改定妆表再喂。不再默认「三处锁脸词重复」与固定负面词长清单；一次清楚指认 + 至多一句 `same face throughout`。
- **参考图数量**：官方建议约 ≤10 个不同主体参考；3 人以上逐人核对；约 >12 人脸/配饰更易变、15+ 可能少人/重复；不要把人群拆小镜头当身份修复；大 cast 用 checked keyframe（明确站位和动作）。
- **API 语法 vs 应用内生成**：`previous_video`、`@ImageN/@VideoN/@AudioN` 是 Meta Model API 的字段/标签语法。应用内（Muse 网页/账号池「官方延伸 / 参考图上传」入口）没有这些字段时，做**能力等价映射**：官方「延伸」= `previous_video`；逐张上传参考图并写明用途 = `@ImageN` 命名；上传参考视频选动作/镜头 = `@VideoN`；**不要把映射写成「应用里也有 previous_video 字段」**。接口文档/任务单可写 API 语法；给用户的应用内操作说明必须写应用入口名（如「点官方延伸 / 上传参考图」）。
- **无人物/纯微距**：不编造「人物描写」。**三期：负面词不再默认必填、不渲染长负面清单**——把「不要乱入人脸/文字/变形」等放 QA 检查表；提示词只写正面可见事实（如「画面只有这颗天麻与陶碗」）。若画面出现手，按道具卡管理并写明「只拍手不入脸」。
- **声音二选一**：A 原生音频 + 参考音频锁声；B 配音先行（先定配音情绪/语速→按时长写视频提示词定嘴型）。开工选定写进 `project.json.sound_route`，不混用。语言/口音只有当次明确要求才执行，无默认口音。每段只一个人说话。
- **文本由后期合成**：视频/图像模型不拼字。提示词里写「画面中不出现任何文字；题字后期合成为准」，同时给留白区与文字稿（文字稿归 `ledger/onscreen_text.md`）。
- **提示词密度 / 对账 / 首帧门（2026-12-22 批准，详见 `references/15-prompt-density.md`）**：结构 10 项+五件套+0.1 秒硬门；因果链（支撑/重心、视线先行、惯性/回弹）按适用性必填；不设跨路线字数军令状，写实真人 10 秒渲染全文 `<800字/10s` 红灯、`800–1,199` 黄灯；`requirements_matrix` 逐条对原话、must 项静默删=失败；`beauty_anchor` 必填；video 必须有已批首帧/G3；只有 `task_io.py dispatch-ready` 通过才能派给并行账号。**摘要不能当生成提示词。**
- **去 AI 味 / 真实感（三期，详见 `references/14-deai-realism.md`）**：
  - 官方优先：10s 甜点是质量/遵循度参考；>20s 的单镜若要不断开写 `one continuous shot, no cuts` 并查片（官方：长镜可能自添跳切）。
  - 写实真人/UGC/伪纪录：可选吸收「主动造瑕疵」——具体的光学/皮肤/旧衣/环境/声场/微表情；不写 8K/电影级光效/无瑕皮肤/美颜；不写「湿透」到全环境（局部化，如 jacket damp, face/hands dry）。
  - **微距/工艺/产品**：只借材质真实（自然纹理不匀/微划痕/釉点/水渍/自然噪点），**不借手机前置/旧衣/毛孔/对焦拉风箱**；是否加「旧/磨损」进农产品 = 待用户拍板；未批不改一期镇远案。
  - **漫剧/动画**：造瑕疵改为画风层的纸纹/线抖/笔触/墨晕/上色不匀；不把真皮肤/旧衣贴给画出来的角色。
  - **微表情**：写可观察动作（视线/眨眼/唇/呼吸/手/肩）+ 秒窗 + 留白；不写抽象情绪词；每 2–4 秒 1 个主微动作 + 1–2 个附带；对话/口播/近景演技用。
  - **声音**：无人声写 `no speech`、无配乐写 `no music`（官方原句；可能失效 → 后期替换音轨）；画外旁白镜不写 no speech；台词引号+说话人+只出现一次；换说话人先剥上段音轨。
  - **后期顺序**：生成 720p/24fps 原片 →（交付需要时）FFmpeg Lanczos 1.5× → 1080p → 题字/字幕/Logo 只在升频后叠加 → 音频/封装；不宣称原生 1080p/无损。
  - **成本/留片率**：验收必须记 generated_seconds / usable_seconds / keep_rate / cost_per_usable_sec / redo_cost；预算写 cost_plan + stop_loss。30% 留片率只是外部单例情景，不是承诺。

## 7. 文案去 AI 味（编剧与旁白）

- 短句，一句一意；能删的字都删。删段末总结、删「不是……而是……」对仗、删「让我们……」「这不仅仅是……」讲解腔。
- 数字只留关键的（1 个为佳），其余换成可见的物与动作。
- 不编没有的亲身事、不编地方典故；专名、习俗、产品、产地、功效、产业数字先查证，查不到用生活动作和原创祝愿。
- 文案与画面分工：画面能看见的不复述；旁白补画面看不见的意思。
- 微表情/表演层：台词与动作之间留「思考拍」；把抽象情绪改成可见的视线/嘴角/呼吸/手部小动作（写实/口播/近景演技；见 `references/14-deai-realism.md` §5）。
- 禁用词表与逐条自检见 `references/02-script-copywriting.md`，脚本 `engineering/copy_lint.py` 只做机械提示，不代替人读。

## 8. 设计分与评审（可量化、可复现）

10 个维度，总分 100，权重说明与 0–3 级锚点在 `references/05-design-rubric.md` 与 `engineering/rubrics/design_rubric.json`。核心权重给到被批评的三处：文案 13、材质链 15、构图/镜头 10、钩子 12、单一核心意象 12；其余：色彩与光 8、镇远识别度 10、助农 8、声音 6、生成可行 6。
- 每条评分必须有证据（引用剧本原句/分镜镜号/资产编号/画面位置缺省「无证据」=0 级）。
- `engineering/design_score.py` 复算；同一 `scores/design-score.json` 两次输出字节一致。
- 门槛：≥85 可进 G2；70–84 打回修改；<70 重做。**事实造假/未查证是独立否决项**，分数再高也打回。

## 9. 文件、编号与单一事实源

- 每个剧本单独文件夹：`projects/<project-id>/`；不允许两个项目共用资产卡或互相引用。
- 编号：`CHAR-NN`、`LOC-NN`、`PROP-NN`、`COLOR-NN`、`STORYBOARD-KF-NN`；视频段 `SEG-NN`；镜号 `SH-01…`；音轨 `AUD-NN`；题字 `TXT-NN`。
- 事实源：`project.json` = 项目元数据/规格/关卡/声音路线/全自动开关；`scripts/script-candidate.md` = 剧本；`ledger/storyboard.json` = 秒级分镜；`ledger/assets.json` = 资产清单（卡片在 `assets/`）；`ledger/prompts/*.json` = 提示词结构化源（`.md` 只渲染）；`ledger/generation_record.jsonl` = 生成历史；`ledger/acceptance.json` = 验收。其他文档只能引用，不得另写一套数值。
- 修改任何字段先改事实源，再跑 `engineering/validate.py --project <dir>` 与 `enginering/design_score.py --check <scores/design-score.json>`。

## 10. 生成、验收、返修

- 任务单格式与状态机见 `references/08-executor-interface.md`；`auto` 默认 `false`；`needs_confirmation` 默认 `true`；`dry_run` 与 `executed` 必须显式区分。
- 每段生成后：① ffprobe 实际时长/帧率/分辨率/音轨 ② 按镜抽首尾+中点+动作高峰帧，**另抽每个接缝 ±1 帧、每 1 秒一帧** ③ 人眼看脸/动作/运镜/场景/接缝/材质转场/题字；**身份与细节分开判** ④ 给出 pass/fail 与证据、**第一漂移时间** ⑤ 记录总生成/可用次数与失败原因 ⑥ 设计分复评。参考：`references/07-acceptance-retake.md`。
- **单次成功只写单次成功**；同配置至少 2 次通过才写「可复现（探索性）」；不拿单次成功冒充稳定。
- **安全拦截**：记录 `status`、`error.code`、`retryable`、`block_reasons`；原因不明就写不明；不换号硬冲，不将拦截过的参考媒体再喂下一轮。
- 音频口型、台词重音、方言听感：执行 Agent听不见，交用户终验，**不许说「没问题」**。若写 `no speech`/`no music`，抽听/看口型确认是否被模型忽略；被忽略就后期替换音轨（`14` §6）。
- **后期顺序（三期）**：720p 原片 →（交付要 1080p 时）Lanczos 1.5× 升频 → 题字/字幕/Logo → 音频/封装；字幕绝不先于升频；最终报告实际分辨率与是否插值。
- **成本/留片率（三期）**：每次验收写 `generated_seconds / usable_seconds / keep_rate / cost_per_actual / cost_per_usable_sec / redo_cost`；项目开工前写 `cost_plan {budget_cap, expected_keep_rate_range, max_takes, stop_loss}`；达到 stop_loss 或同失败 2 次即停汇报。没有这些字段不算完整验收。
- 同失败最多 2 次；单镜重抽优先，不做整片重来。返修必须写「改哪、为什么、凭什么说改对了」。

## 11. 给执行 Agent的接口（摘要）

- 目录：`（本地路径已删）`（待办）→ 执行 Agent读 → `receipts\` 回写。
- 一单一文件：`<project>__<type>__<id>__v<NN>.json`；类型 `image | video | edit | audio`。
- 必填：`task_id, project_id, type, priority, prompt, prompt_sha256, params, refs, acceptance, needs_confirmation, auto, gate_refs, created_at, callback`。
- 执行 Agent回执：`status, executed, artifacts, attempts, failures, metrics, prompt_sha256, completed_at`。
- `engineering/task_io.py` 做校验/回执闭环；dry-run 用 `dryrun/mock_xiaomu.py` 模拟，不触网、不出片。详见 `references/08-executor-interface.md`。

## 12. 旧技能与本技能的关系

旧技能全部降级为参考资料；退役/合并/保留清单、逐条原文依据见 `references/09-legacy-disposition.md` 与 `（本地路径已删）`。在旧技能被批准退役前：**同一请求只允许一个总控入口**，命中本技能就不再叠加触发旧技能；旧技能的生成通道（Renoise/HappyWan/可灵等）一律不用。

## 13. 模板索引

- 四类路线骨架：`templates/route-notes/micro-material-transition.md`、`culture-tourism.md`、`comic-drama.md`、`generic-brand-product.md`
- 提示词模板：`templates/prompts/video-prompt.template.md`、`image-prompt.template.md`、`script.md`、`storyboard.md`、`asset-card.md`
- 项目模板：`templates/project/`（与 `engineering/new_project.py` 同步）
- 评分表：`engineering/rubrics/design_rubric.json`
- 校验：`engineering/validate.py`、`design_score.py`、`copy_lint.py`、`task_io.py`
- 三期去 AI 味：`references/14-deai-realism.md`
- 2026-12-22 提示词密度/对账/首帧门：`references/15-prompt-density.md`（官方 7 条核对/三路线造瑕疵/10 项去塑料词/微表情/no speech·no music/升频字幕顺序/成本留片率）
