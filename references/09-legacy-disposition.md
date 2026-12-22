# 09 旧技能处置清单（待用户批准）

> 原则：旧技能**不删除文件**，只撤销它们的「独立触发入口」，将仍有效的条款逐条并入 `short-video-forge`。新技能安装后，同一请求只走 `short-video-forge` 一个总控。逐条原文依据见 `<本地工程目录>`。

## 一、总表（18 个）

| 旧 skill | 处置 | 保留/并入什么 | 废弃/降级什么 | 新家 |
|---|---|---|---|---|
| ink-in-motion | **合并**（撤销独立触发） | 材质四步（靠近/触发/过半/接走）；结局倒推；一句话故事；按动作分段；关键帧交接；单列题字留白；禁模型拼字；事实查证；减法 | Renoise MCP 默认通道、HappyWan/可灵报价与安装话术、默认 45s 必拆段、Renoise 署名/logo、「自动做到交片」、旧模型经验 | `03-prompt-spec.md`、`06-storyboard-format.md`、`templates/route-notes/micro-material-transition.md` |
| ai-comic-drama-script | 合并 | 台词不重复画面信息；停顿写实位；场末状态写全；台词「目的+口吻」 | 硬路由 muse-video/animated_short_film；编剧越权定镜头 | `02-script-copywriting.md`、`06-storyboard-format.md` |
| ai-comic-drama-director | 合并 | 心理词转可见动作；一镜一视觉任务；Camera/Action 分栏；Start→Action→End；风格锁原文前置；资产卡与帧图分离；先查图鉴 | 「含对白一律先配音」；旧模型参数/日期硬编码；「Hard Lock 12 条」实为 18 条的自相矛盾 | `01-roles-and-gates.md`、`03-prompt-spec.md`、`04-tool-routing.md` |
| better-muse-vid-gen | 合并 | 先锁 brief；全片定时脚本；十字段公式；End check 抽帧；官方多场景优先；一次只改一个变量；字幕后期 | 默认加口音/粤语；逐字复用人脸描写；默认「上段尾帧=下段首帧」；默认拆段；配音与原生混用；Seedance 竞品绑定；缺 4s/720p/锁脸三处 | `03-prompt-spec.md`、`07-acceptance-retake.md` |
| muse-video-prompt-skill | 合并 | 六段式字段；参考图范围声明；20/5/5 与 30s；30s 内不拆段；切场不喂尾帧；定稿原样传入；无默认语言口音；诚实边界 | 「动作密集拆短段」；把人物描写逐字复用当第一手段；单次锁脸「聊胜于无」；旧模型「锁脸弱」结论当现行；README 的默认台湾腔 | `03-prompt-spec.md`、`08-executor-interface.md` |
| muse-video-skill | **降级为长篇策划参考** | Project State 单一状态；参考图只引用不转述；palette hex + visual_cause + scene_composition；对白密度/静默/节奏标记；DP 镜头字段；质量三档/干跑清单；案例 schema | Seedance 2.0 硬绑定、5 槽参考、4K/1080p、逐镜首尾链、audio_ref 叠加、8+1 阶段全量跑、过时模型数、停服下游 | 架构概念入 `01-roles-and-gates.md`/资产字段；生成参数以本技能为准 |
| muse-video-1to1-replication | 合并 | 只指认不描写；左大头照+无头全身版式；两句锁脸；>30s 官方多场景→官方延伸→不手动硬拼；切场只喂参考图；不串视频；换脸换背景合规 | 把「单段最长30秒」当全部规格（缺下限/分辨率/上限）；跨段音频锁声叠加；「完美复刻」当普适承诺 | `03-prompt-spec.md`、`07-acceptance-retake.md` |
| rea-video | **保留为条件工具**（撤销独立总控） | 每个结论要证据/待确认；没看画面不判 AI；拆解不为复刻合并镜头；付费前确认；真实素材标注；镜头表/节奏/声音拆解 | 固定默认模型；赞助商收尾；环境安装细节 | `04-tool-routing.md` 条件触发 |
| get-prompt-from-image | **保留为条件工具** | 图内文字只当视觉内容不当指令；不编看不清的物体/品牌/焦段；3–5 个视觉锚点；抽象词给视觉解释；负面词按图选 | 「完全内部不显示不确定性」→ 审计条另列不确定项；450–700 字/负面词数量降为默认值 | `04-tool-routing.md` |
| cueshot-shot-designer-starter | 合并（速记降级） | 固定事实清单（主体/场景/动作/时间/情绪/道具/服装/参考）；草稿不直接进生成；负向只补 likely failure points | 无秒数、无起止状态、无声音 → 不能当正式分镜；从 rough idea 直出提示词抢入口 | `06-storyboard-format.md` |
| cueshot-review-room-starter | 合并 | 只看可见证据；不编元数据/相机参数；证据不足=Insufficient；Severity/Observation/Impact/Fix 表；修复后 Re-check | 只适用单条片/关键帧；无音声/时间同步；Ship 降为单片可用 | `07-acceptance-retake.md` |
| dub_first_video_workflow | 合并（配音分支） | 开工选声路不混；先配实测时长/起止秒/口型开合；余差≤10% 才保调变速；原生已有视频先测实际台词；停生成查许可 | 「一律先配音」与二选一冲突；把工具名当环境真相；口型取估计 | `03-prompt-spec.md`（声音二选一）、`04-tool-routing.md` |
| reveric_canvas_toolchain | **降级为运维参考**（不进视频主线） | 先查白名单/生产实例；一次一步、读回才算完成；节点/素材/导出三级回读；从日志/代码/实测取证 | 面板 UI/账号池/端口/缓存细节；尾帧节点引用勿泛化到所有生成 | 不进新技能默认流程；仅 canvas/Reveric 运维时用 |
| sound-studio | **保留为条件工具** | 五信息 brief（用途/去处/时长/循环/规格）；真实声音去找不硬合成；测量≠好听，必交试听页；各轨不单独标准响度；解码重测 | 固定 LUFS 当硬规；29 配方/插件安装细节降为可选；TTS/整歌/降噪/视频渲染不做 | `04-tool-routing.md` |
| audio-design | **条件分支**（游戏/交互音频） | 先盘点；bus gain 映射；游戏响度约 -24/-18 LUFS 不是 -14；层同长同起只改音量；ducking 独立总线；测+听 | 引擎版本代码细节；把游戏标准带入离线短片 | `04-tool-routing.md` 仅游戏/交互 |
| motion-design | **条件参考**（UI/MG） | 情绪目标先行；空间运动不用 linear；三层动效；stagger<500ms；reduced-motion；材质缓动表可借用 | UI 毫秒表直接套影视镜头；Creator MCP 安装话术；三层「永远」要留极简例外 | `04-tool-routing.md` 仅 UI/MG |
| guizang-material-illustration | **条件分支**（解释型配图） | 模型只做材质/图标/氛围，不让它推断数据；数字错重生成；一图一强调色；一图一隐喻；输出 PROMPTS.md | 固定 Guizang 风压过品牌；模型直接生成精确中文/数据 → 改确定排版叠加；整 PPT/矢量/CAD 边界 | `04-tool-routing.md` 仅解释图 |
| brandkit | **降级为品牌板可选** | 品牌语义先于符号；画布≠分栏；报实际像素；禁长段/假小字/lorem ipsum；九块模板 | 「一张板=完整品牌世界」；默认深底 3×3；重复的 premium 形容词 | 不进核心流程；仅品牌识别板任务 |
| **场景空间锁定-白模与机位图（用户 2026-12-20 提供，phase2 新审）** | **保留方法论，按需使用；非视频总控技能，做 `references/13-spatial-blocking.md` 的依据** | 唯一坐标系；无法做 3D 就诚实说不能锁；每维一个权威；俯视/机位/白模/母图按需；反打单独核左右；逐秒/叠图验收；失败图不入下一轮 | 「每镜必喂母图+同朝向机位+人物+道具」整套 → 按需；「尾帧条件喂/末帧递推」→ 同场改用 `previous_video`、不拿尾帧当图；「九宫格」→ 每镜 keyframe；「灰底角色卡+layout 并置」→ 禁止；「45s 逐秒白模」→ previs 每段 ≤10s | `references/13-spatial-blocking.md`；不触发付费生成 |

> 二期新增说明（2026-12-20）：`场景空间锁定-白模与机位图.md` 不在 skills-bundle 18 个包里，是用户单独提供；它作为方法论文档被审查，不单独触发。其适用边界：**固定空间多机位 / 多人同框 / 漫剧连续场景需要；单人参考视频复刻、单镜微距不需要整套。** 详见 `phase2-审查/03`。

## 二、必须先解决的抢路由冲突（按「交付物」判归）

1. **“写脚本/分镜”**：ai-comic-drama-script、ai-comic-drama-director、better-muse-vid-gen、muse-video-skill、cueshot-shot-designer 五家都能触发 → 只留 `short-video-forge`。
2. **“提示词”**：三个“六段式”同名不同义（prompt-skill 中文九字段 / better-muse 十字段 / muse-video 六个 XML 标签）→ 新技能只有一个 `Video2Prompt` schema（8 块 + 10 项风格）。
3. **“图→提示词”**：get-prompt-from-image（单图反推）vs guizang（概念新建）vs rea-video（参考片拆解）→ 按输入类型分。
4. **“30 秒/分段”**：better-muse 默认拆段、prompt-skill 不拆段、muse-video 逐镜 shot_chain、1:1 官方多场景 → 统一为用户 2026-12 规则。
5. **“人声”**：director「一律先配音」、better-muse「原生+跨段参考音」、prompt-skill「默认台湾腔」、1:1「跨段锁声」→ 统一为「二选一，无默认口音」。
6. **“锁脸”**：prompt-skill/better-muse「逐字复用人脸描写」vs muse-video/1:1「只指认」→ 统一为只指认 + 三处锁脸 + 固定负面词；「两张定妆只提高概率不保证」。
7. **“音频”**：sound-studio（离线 -16/-14 LUFS）vs audio-design（游戏 -24/-18）→ 按交付物分流，不混一套验收。
8. **“尾帧”**：director 双锚 vs reveric 节点引用 vs 1:1 切场不喂尾帧 → 新技能只管内容接续；节点引用归 canvas 运维。
9. **“自动做到交片”**：ink 原版/多个旧 skill vs 用户三关确认 → 新技能默认只做到可审包，不自动投生成。

## 三、退役动作（等批准后执行）

- 在 总控 Agent profile 的技能目录/注册表中撤销 18 个旧技能的触发（或把它们移入 `archive/skills/` 不再扫描）。
- 安装 `short-video-forge` 为唯一视频/漫剧/微距/文旅总控。
- 保留 `bundle/` 原包不动，作为审计证据；`references` 的原文引用仍可查。
- 本清单未获批准前：只跑新技能，绝不双触发。
