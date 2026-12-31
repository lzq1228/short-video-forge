# 09 旧项目迁移与方法来源

从旧版升级可直接安装 1.3.1。先保存旧目录和本地修改，备份放在技能发现目录外。对照项目约定，按需迁移已确认的特殊要求。只启用一个入口。旧版文件和批准记录留在原项目，不拿另一套工作流的示例替代本项目的决定。需要回退时恢复备份及对应配置，重新验证入口和已存定稿。

仓库保留了剧本、分镜与首帧三关、角色整套指认和可选的外部样本调研。旧版两段示例仅用于接缝测试。新版按实际请求保存全文，见[逐段复核](15-prompt-density.md)。旧工程的调度服务和校验器仍由原项目维护，相关接口见[交接说明](08-executor-interface.md)。

1.2.1 的分镜源和已存全文可原样取用。1.3.0 增加按需参考和可选输入比对工具，不重写既有文件，也不补造历史回执。1.3.1 可用旧清单核验待发请求，需有获批正文摘要、画幅和帧率。旧清单缺字段时保留原件，按实际证据补核，别从待发请求倒填。旧定稿要加入新资产时另存候选，单独复核改动。

## 方法来源与适用范围

DDJCXX 的 Muse Video 2 写作经验与 ink-in-motion 提供了观察动作、材质转化和落笔时序的思路。舞蹈参考库出处与署名要求见[工具说明](04-tool-routing.md)。示例剧本与动作练习均为虚构。仓库不包含外部项目原文、媒体、账号、工程执行器或使用其他素材的授权。

以下仅借鉴设计方法，未复制代码、原模板或媒体。项目版本按查阅时提交固定，不对本包另授开源许可。

- LuoJiangYong/muse-video-skill，[入口](https://github.com/LuoJiangYong/muse-video-skill/blob/54c01dc06f208a2295a325ea6eda963f43de46e7/SKILL.md)，[MIT](https://github.com/LuoJiangYong/muse-video-skill/blob/54c01dc06f208a2295a325ea6eda963f43de46e7/LICENSE)。把创作、实际执行文本、复盘和交接拆开，对应本包 08、15 与验收记录。
- nutllwhy/seedance-tvc-director，[入口](https://github.com/nutllwhy/seedance-tvc-director/blob/730a79268106898b3be74119006a0c89453af8d7/seedance-tvc-director/SKILL.md)，[说明](https://github.com/nutllwhy/seedance-tvc-director/blob/730a79268106898b3be74119006a0c89453af8d7/README.md)，[MIT](https://github.com/nutllwhy/seedance-tvc-director/blob/730a79268106898b3be74119006a0c89453af8d7/LICENSE)。取按时长重排信息、预留动作完成态、核手部和空间交接的方法，对应 06、07 与微距结尾。不沿用该模型的规格和调用途径。
