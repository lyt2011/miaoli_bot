# Changelog

本项目所有重要变更均记录在此。格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)，
版本号遵循语义化版本（[SemVer](https://semver.org/lang/zh-CN/)）。

每个版本的完整记录单独存放在 [`CHANGELOG/`](CHANGELOG/) 目录下（文件名 `v<版本号>.md`），
本文件只保留索引：**版本号 + 日期 + 一句话摘要 + 链接**。

> **发新版时**：新建 `CHANGELOG/v<版本号>.md`（格式参照上一版），并在下方索引**顶部**插入一行。

## 索引

- [v0.59.1](CHANGELOG/v0.59.1.md) — 2026-11-26 — ⏱️ `time_inject` 从 `ON_BEFORE_REQUEST` 挪到 `ON_AGENT_START`：时间注入改成一轮跑图只注入一次，避免工具循环里反复追加新 `HumanMessage` 把跑图续命
- [v0.59.0](CHANGELOG/v0.59.0.md) — 2026-11-25 — 🧵 `thread_id` 读取收口成 `api.get_thread_id()`，`human_injector` 注入表按会话分层（`inject_human` 增 `thread_id` 参数，破坏性）
- [v0.58.0](CHANGELOG/v0.58.0.md) — 2026-11-24 — 💉 新增 `human_injector` 子插件：常驻注入的上下文片段渲染成一条 `HumanMessage`，固定 id 每轮替换，undo 才消失
- [v0.57.0](CHANGELOG/v0.57.0.md) — 2026-11-24 — 🌐 图内带上消息来源平台：`GraphState.platform` + `HumanMessage.additional_kwargs`，正文与缓存不受影响
- [v0.56.1](CHANGELOG/v0.56.1.md) — 2026-11-18 — 🎭 把「正文即发送」这条框架事实以常量 `OP_PROMPT` 注入回提示词，恢复 `inject_output_protocol` 节点
- [v0.56.0](CHANGELOG/v0.56.0.md) — 2026-11-17 — 🧱 删掉输出协议资产与它的注入节点，`prompts` 只剩人设；`SOUL.md` 整篇重写，只写角色不写渠道（破坏性）
- [v0.55.0](CHANGELOG/v0.55.0.md) — 2026-11-15 — 🧱 图的进出口收成 `state["input"]` / `state["output"]`，`main.py` 不再拼 `HumanMessage`、也不再从 `messages` 末条猜回复（破坏性）
- [v0.54.1](CHANGELOG/v0.54.1.md) — 2026-11-15 — 📝 人设与输出协议按真人闲聊语料实测收紧：话尾改偶尔用、一轮通常两条、新增长度与收尾约束
- [v0.54.0](CHANGELOG/v0.54.0.md) — 2026-11-15 — 🧱 模型客户端工厂搬进 `base_llm`，`api.get_model_info` / `get_provider_info` 改返回对象（破坏性）
- [v0.53.0](CHANGELOG/v0.53.0.md) — 2026-11-14 — 🧱 压缩与重试挖成库型子插件 `base_compact` / `base_llm`，`easier_send` 与 `meme_ops` 迁去 `miaoli_qq_channel`；主包不再认识 QQ、不持有提示词资产（破坏性）
- [v0.52.0](CHANGELOG/v0.52.0.md) — 2026-11-14 — 🔁 模型调用收出 `core/llm/call_llm` 带重试入口 + `MaxRetryLimitError`（重试判据暂留恒 False 的桩）；人设重写：称呼固定「杂鱼」、越界请求改成「不做不陪聊 + 岔开」、话尾三个符号分工写清
- [v0.51.2](CHANGELOG/v0.51.2.md) — 2026-11-14 — 📝 五十余处文档与代码不符逐条修正：优先级、字段名、目录树、工具数、依赖版本、死链
- [v0.51.1](CHANGELOG/v0.51.1.md) — 2026-11-14 — ✏️ 工具调用展开格式从 `名字(参数)` 改成 `名字 -> 参数`，参数里的括号不再和模板收尾括号粘连
- [v0.51.0](CHANGELOG/v0.51.0.md) — 2026-11-14 — 🧱 剪枝从 `TokenPruner` 类收成 `prune_messages` 函数（浮点 token / 索引删除），`pending_tool_fixer` 去掉全部配置并认 `invalid_tool_calls`（破坏性）
- [v0.50.1](CHANGELOG/v0.50.1.md) — 2026-11-13 — 🌸 人设补一段关系边界：能走到女朋友，简单接触由着来，越界的一律不接，老婆的位置不当
- [v0.50.0](CHANGELOG/v0.50.0.md) — 2026-11-13 — 🧱 工具授权改成按会话授权：`Permission.mode` 换成 `allowed`（`"all"` / `thread_id` 列表 / `null`），配置形状不兼容（破坏性）
- [v0.49.2](CHANGELOG/v0.49.2.md) — 2026-11-13 — 🔧 工具通道改写成「正文自动送达」的事实与判断句，替掉禁令堆叠；删掉 `## 通用机制` 里重复的那一条
- [v0.49.1](CHANGELOG/v0.49.1.md) — 2026-11-13 — 🔧 修 0.49.0 的行为回归：普通对话被发送工具发了一遍、正文又发一遍；`### 工具通道` 把约束和四类用途放回同一节
- [v0.49.0](CHANGELOG/v0.49.0.md) — 2026-11-13 — 🎭 人设与输出协议按「脱离框架还成不成立」重划边界：协议只剩框架机制（2427 → 637 字符），人设改散文承接全部语气（1258 → 1113 字符）；压缩 utils 收成三个估算入口并统一 0.47 来源（破坏性）
- [v0.48.3](CHANGELOG/v0.48.3.md) — 2026-11-12 — 🧹 纯结构清理：`check_pointer_adapters` 改名并让三个适配器文件对上类名，删掉没人用的 `core/scheduler/` 与 `BaseTimer`，修跨两层导入与 `ToolObtainanle` 拼写，README 中英对齐真实目录
- [v0.48.2](CHANGELOG/v0.48.2.md) — 2026-11-11 — 🔍 `web_search` 补一段 `web-search-helper` 提示词段：什么时候值得查、`count` 给多少、搜完怎么用；只提高搜索倾向，不下「必须搜」的硬指令
- [v0.48.1](CHANGELOG/v0.48.1.md) — 2026-11-11 — 🎚️ 六处 `NORMAL+n` / 字面量优先级换成档位常量，事件内执行顺序逐一比对一致；`manifest.toml` 删掉已无引用方的 `pillow` / `tiktoken`
- [v0.48.0](CHANGELOG/v0.48.0.md) — 2026-11-11 — 🗜️ 压缩从「三个图事件 + `context_compactor` 子插件」收回成 `base_nodes` 的一个节点 + 一段区间，切点按「用户原话整组」求，删掉 `context_compactor` 与三个事件（破坏性）
- [v0.47.0](CHANGELOG/v0.47.0.md) — 2026-11-11 — 🗄️ `prompts` 改用不落盘的 `UntrackedSectionPatch`，每轮不再往 `checkpoint_blobs` 写提示词段集合
- [v0.46.0](CHANGELOG/v0.46.0.md) — 2026-11-10 — ⏱️ 时间戳去掉秒（`%H:%M`）、`interval` 加 `ge=60` 下限，假精度不再进上下文（破坏性）
- [v0.45.0](CHANGELOG/v0.45.0.md) — 2026-11-10 — 🕒 新增 `time_injector` 子插件：时间快照走 `messages` 尾部追加、静态说明走 `prompts`，避免每轮撞碎 `SystemMessage` 的前缀缓存
- [v0.44.0](CHANGELOG/v0.44.0.md) — 2026-11-10 — 🧱 平台对称性交给框架：通道自报 `platforms`、`reply(platform, thread_id, content)` 原路带回，`to_text()` 删除、改用基类 `__str__`（破坏性）
- [v0.43.0](CHANGELOG/v0.43.0.md) — 2026-11-10 — 🧱 通道消息新增 `to_content()`，进图内容不再先压成文本、纯图片消息不再被当空丢掉；`safe_run_graph` 改成「`state` + `context` + 仅关键字 `thread_id`」，`ChannelDrainResult` / `_drain_c` 收进 `core/notice_channel`，补 `ShareStore` 与工具注册器用例（破坏性）
- [v0.42.0](CHANGELOG/v0.42.0.md) — 2026-11-09 — 🧱 一轮取空、一轮跑完：`drain()` 交回 `List[BaseChannelMessage]`（一个会话一条），`tick` 改成串行跑图并把 `thread_id` 写进日志，顺手修掉 `ainvoke` 首参写成关键字的问题（破坏性）
- [v0.41.0](CHANGELOG/v0.41.0.md) — 2026-11-09 — 🧱 按会话跑图：`thread_id` 从常量 `"main"` 变回消息自带，锁拆成每会话一把，通道协议收窄成 `to_text()` + `reply(thread_id, text)`，唤醒换成 `tick` + `RUN_REQUESTED`，新增 `tick` / `graph` 配置段、`thinking` 改名 `thinking_effort`（破坏性）
- [v0.40.0](CHANGELOG/v0.40.0.md) — 2026-11-08 — 🧱 模型侧配置收进 `llm` 段（`LLMConfig`），新增 `thinking` / `thinking_efforts`（破坏性）
- [v0.39.2](CHANGELOG/v0.39.2.md) — 2026-11-08 — 🧱 `store_set()` 加 `overwrite` 开关，有意覆盖不再打撞键告警
- [v0.39.1](CHANGELOG/v0.39.1.md) — 2026-11-07 — 🧱 修掉 `on_close` 漏丢 `MAIN_READY`，输出协议重写成「闸门已放行」视角、人设补三条说法
- [v0.39.0](CHANGELOG/v0.39.0.md) — 2026-11-06 — 🧱 消息入口改成可插拔的通道，QQ 侧拆成平级插件 `miaoli_qq_channel`，`miaoli_pipeline` 并回主包、`core/` 重新分层，注册一律返回注销函数（破坏性）
- [v0.36.0](CHANGELOG/v0.36.0.md) — 2026-11-02 — 压缩提示词内置进代码且计入阈值判定，`prompts` 段名统一为连字符（破坏性）
- [v0.35.2](CHANGELOG/v0.35.2.md) — 2026-11-02 — 压缩合并内容时正确读取 `additional_kwargs` 里的思维链
- [v0.35.1](CHANGELOG/v0.35.1.md) — 2026-11-02 — `get_model_info` / `get_provider_info` 恢复返回 dict，`model` 校验补上 `raise`，`build_prompt` 空提示词不注入且段排序稳定
- [v0.35.0](CHANGELOG/v0.35.0.md) — 2026-11-02 — LLM 客户端改为按 `providers[].client` 选实现（ChatOpenAI / ChatDeepSeek / ChatAnthropic），api 层拆成一组 `*_ops`，三个子插件改名，新增三个 Error（破坏性）
- [v0.34.1](CHANGELOG/v0.34.1.md) — 2026-11-02 — 导入分块拆出跨包自引用与同包相对两块，列对齐改为「换行导入即组尾」
- [v0.34.0](CHANGELOG/v0.34.0.md) — 2026-11-02 — `stores/` / `protocols/` / `adapters/` 收拢进 `core/`，新增 `core/scheduler/`（`Job` + `Once` / `Every`），子插件导入统一收敛到主包 1 层（破坏性）
- [v0.33.2](CHANGELOG/v0.33.2.md) — 2026-11-02 — 上下文压缩合并内容时带上思维链（尚未适配 DeepSeek API，分支暂不生效），`StreamableHttpTransport.timeout` 收敛为 `float`
- [v0.33.1](CHANGELOG/v0.33.1.md) — 2026-11-01 — 全仓 27 个文本文件补齐末尾换行，内容一字未改
- [v0.33.0](CHANGELOG/v0.33.0.md) — 2026-11-01 — 人设与输出协议从主包剥离给 `miaoli_bot_adapter`，删 `data/prompts/` / `prompt_file` / `get_prompt`，新增 `inject_time` 子插件，`load_from` 收紧为 `DirectoryPath`（破坏性）
- [v0.32.2](CHANGELOG/v0.32.2.md) — 2026-10-31 — 删干净 `search_memes_by_tags` 留下的死方法与 SQL 常量，`tp_sort2` 改名 `topology_sort_plugins`，补掉最后一条 ruff 报错
- [v0.32.1](CHANGELOG/v0.32.1.md) — 2026-10-31 — 新增 `PluginTopologyRuntime` 与 `tp_sort2`，拓扑排序的另一种写法（尚未接入加载流程）
- [v0.32.0](CHANGELOG/v0.32.0.md) — 2026-10-31 — `tp_sort` 从占位实现成真的拓扑排序，`Plugin.dependences` 与重复依赖校验落地，运行时上下文新增 `custom_status`
- [v0.31.0](CHANGELOG/v0.31.0.md) — 2026-10-30 — 没有 event 时跳过 ob11 解析而不是丢弃整轮，执行锁改名 `invoke_locks` 并进共享容器，`base_system_tools` 四个工具改返回字符串（破坏性）
- [v0.30.2](CHANGELOG/v0.30.2.md) — 2026-10-29 — 私聊首条不再走 `event.reply`，统一用 `easier_send`
- [v0.30.1](CHANGELOG/v0.30.1.md) — 2026-10-29 — 新增英文 README `README/en.md`，根 README 顶部加入语言互链
- [v0.30.0](CHANGELOG/v0.30.0.md) — 2026-10-29 — 删掉按标签检索表情包的工具，标签随 `inject_memes` 常驻注入，`MemeSqlite` 方法重排重命名并收紧 SQL（破坏性）
- [v0.29.2](CHANGELOG/v0.29.2.md) — 2026-10-29 — Loader 暴露 erred/prepared/loaded 只读属性，卸载时汇总加载失败的子插件
- [v0.29.1](CHANGELOG/v0.29.1.md) — 2026-10-29 — 修复 on_close 先清共享容器再卸子插件，17 个子插件停用全部 KeyError
- [v0.29.0](CHANGELOG/v0.29.0.md) — 2026-10-29 — 子插件框架重写为 `core.Loader`，`plugin.toml` 改 `metadata.toml`，注册器迁入 `core/registries`，子插件 `on_close` 对称摘除（破坏性）
- [v0.28.0](CHANGELOG/v0.28.0.md) — 2026-10-21 — 状态通道 prompt 改名 prompts，intent_recognition 修工具循环匹配错位，meme_ops 用常驻 memes 段取代 list_memes（破坏性）
- [v0.27.2](CHANGELOG/v0.27.2.md) — 2026-10-21 — 意图注入段加一行引导语，说明内容不保留、有用就去读原文件
- [v0.27.1](CHANGELOG/v0.27.1.md) — 2026-10-21 — 统一补齐全仓库 .py 末尾换行，模板新增 with_path
- [v0.27.0](CHANGELOG/v0.27.0.md) — 2026-10-21 — 意图注入段追加 (from <文件路径>) 来源标记
- [v0.26.1](CHANGELOG/v0.26.1.md) — 2026-10-21 — 修复 recognize_intent 优先级写反，意图提示词从未进入上下文
- [v0.26.0](CHANGELOG/v0.26.0.md) — 2026-10-21 — 新增 any_keywords / min_keywords 规则并统一四种规则的命名语义（破坏性）
- [v0.25.1](CHANGELOG/v0.25.1.md) — 2026-10-21 — 新增 intent_recognition 子插件，按规则匹配末条消息注入意图提示词
- [v0.25.0](CHANGELOG/v0.25.0.md) — 2026-10-20 — meme_ops 配置拆成 database / help_doc 子配置，节点改名 inject_doc（破坏性）
- [v0.24.0](CHANGELOG/v0.24.0.md) — 2026-10-20 — meme_ops 提示词外置成文件，enable 真正生效（破坏性）
- [v0.23.1](CHANGELOG/v0.23.1.md) — 2026-10-20 — 移除压缩守卫，修掉其防御过度的问题
- [v0.23.0](CHANGELOG/v0.23.0.md) — 2026-10-20 — context_compactor 配置分层，修复二次压缩守卫从未生效与压缩节点必抛 NameError（破坏性）
- [v0.22.3](CHANGELOG/v0.22.3.md) — 2026-10-20 — meme_ops 新增 inject_helper 节点，注入表情包使用提示
- [v0.22.2](CHANGELOG/v0.22.2.md) — 2026-10-20 — 修复人设提示词从未进入上下文，新增 inject_soul 节点注入 soul 段
- [v0.22.1](CHANGELOG/v0.22.1.md) — 2026-10-20 — 补齐 should_compact 缺失的 Abort 导入，二次压缩拦截此前从未生效
- [v0.22.0](CHANGELOG/v0.22.0.md) — 2026-10-20 — 图管线抽出为独立包 miaoli_pipeline、提示词改用 SectionPatch 分段通道、压缩拆成三段事件（破坏性）
- [v0.21.0](CHANGELOG/v0.21.0.md) — 2026-10-19 — qq_adapter 更名 ob11_adapter、根配置改回 List[Provider] + List[LLM]、新增 miaoli_bot_adapter 子插件（破坏性）
- [v0.20.0](CHANGELOG/v0.20.0.md) — 2026-10-18 — 新增 api 门面层，子插件不再直接操作 SHARE_STORE（破坏性）
- [v0.19.1](CHANGELOG/v0.19.1.md) — 2026-10-18 — 修复提示词里「叫对方雑魚」与「直接称呼名字」的人设冲突
- [v0.19.0](CHANGELOG/v0.19.0.md) — 2026-10-18 — mcp_adapter_demo 转正为 mcp_adapter，reusable 上提到 server 层，提示词更新到 v1.6（破坏性）
- [v0.18.2](CHANGELOG/v0.18.2.md) — 2026-10-17 — 修复 tool_attachment_fixer 的 flush 时机缺陷（issue #1），清理冗余守卫
- [v0.18.1](CHANGELOG/v0.18.1.md) — 2026-10-17 — 文档版：记录 tool_attachment_fixer 的两个缺陷，本版无代码改动
- [v0.18.0](CHANGELOG/v0.18.0.md) — 2026-10-17 — 子插件配置外置 + 权限表精简 + 两处插件改名
- [v0.17.4](CHANGELOG/v0.17.4.md) — 2026-10-16 — 修复「整条图流水线静默失败」
- [v0.17.3](CHANGELOG/v0.17.3.md) — 2026-10-16 — 修复 tool_attachment_fixer 把图片消息插进 ToolMessage 段中间导致的 400
- [v0.17.2](CHANGELOG/v0.17.2.md) — 2026-10-16 — 并发冲突的最简修复：on_message 按 session_id 加 asyncio.Lock
- [v0.17.1](CHANGELOG/v0.17.1.md) — 2026-10-16 — 提示词资产更新：新增 prompt_v1.5.md，显著压住「说几个字就输出一大串文本」的倾向
- [v0.17.0](CHANGELOG/v0.17.0.md) — 2026-10-16 — 架构重构：qq_bot → qq_adapter（纯解析 adapter）+ 拆出 qq_platform_tools；解析子系统整体迁入 adapter；事件以「字典」进图，而不是把原始 ncatbot 对象塞进 runtime.context；发送从图内节点移回 core 的 main.py
- [v0.16.1](CHANGELOG/v0.16.1.md) — 2026-10-07 — 主 README 同步，本版无代码改动
- [v0.16.0](CHANGELOG/v0.16.0.md) — 2026-10-07 — read_image 支持更多图片格式，并把格式名单写进文档
- [v0.15.0](CHANGELOG/v0.15.0.md) — 2026-10-07 — 新增 send_poke 戳一戳工具，base_platform_tools 目录结构对齐其他子插件，PluginConfig 移除 session_dir
- [v0.14.1](CHANGELOG/v0.14.1.md) — 2026-10-06 — 补上 web_search 的权限声明，并把服务器部署的密钥配置收口
- [v0.14.0](CHANGELOG/v0.14.0.md) — 2026-10-06 — 新增 web_search 子插件（LangSearch 联网搜索），并把 7 个工具函数签名里的默认值全部去掉
- [v0.13.0](CHANGELOG/v0.13.0.md) — 2026-10-06 — 工具附件修复从 base_nodes 拆出、独立成子插件 tool_attachment_fixer（破坏性）
- [v0.12.0](CHANGELOG/v0.12.0.md) — 2026-10-05 — 上下文压缩从 base_nodes 拆出、独立成子插件 context_compactor；GraphState 里「每轮用完即丢」的 6 个键改用 UntrackedValue（破坏性）
- [v0.11.0](CHANGELOG/v0.11.0.md) — 2026-10-04 — 补上 0.10.0 留下的缺口：新增 base_topology 子插件，图重新可端到端跑通
- [v0.10.0](CHANGELOG/v0.10.0.md) — 2026-10-04 — GraphPipeline 重构：拓扑从「静态边」改为「事件节点 + 主动跳转」，控制流从异常改为返回值（破坏性）
- [v0.9.12](CHANGELOG/v0.9.12.md) — 2026-10-03 — 修复 GraphPipeline 增量归约不满足结合律的 bug（0.9.11 及之前的已发布代码里潜伏），并新增两个坏历史修复子插件
- [v0.9.11](CHANGELOG/v0.9.11.md) — 2026-10-02 — LLM 实例改为图内按需创建，并补齐这轮重构留下的坑
- [v0.9.10](CHANGELOG/v0.9.10.md) — 2026-10-01 — _dispatch 加错误处理，并新增「停止分发」信号 PipelineStopDispatch
- [v0.9.8](CHANGELOG/v0.9.8.md) — 2026-10-01 — 发送循环加调试日志
- [v0.9.7](CHANGELOG/v0.9.7.md) — 2026-10-01 — 修复「未设置分隔符时回复被逐字拆成 N 条消息」
- [v0.9.6](CHANGELOG/v0.9.6.md) — 2026-10-01 — 新增 tool_permission_manager 子插件 —— 工具级权限控制
- [v0.9.5](CHANGELOG/v0.9.5.md) — 2026-10-01 — 子插件文档补齐（第二份）
- [v0.9.4](CHANGELOG/v0.9.4.md) — 2026-10-01 — image 段解析新增 is_meme，并把它收窄到 QQ 平台（同时更名）
- [v0.9.3](CHANGELOG/v0.9.3.md) — 2026-10-01 — 把三个「直接 import 却靠传递依赖混进来」的包正式声明
- [v0.9.2](CHANGELOG/v0.9.2.md) — 2026-10-01 — 补齐 aiofiles 依赖声明
- [v0.9.1](CHANGELOG/v0.9.1.md) — 2026-10-01 — meme 子系统的 sqlite 驱动由 rapsqlite 换成 aiosqlite
- [v0.9.0](CHANGELOG/v0.9.0.md) — 2026-10-01 — checkpointer 真正接线（本次为架构级新增）
- [v0.8.3](CHANGELOG/v0.8.3.md) — 2026-10-01 — meme 子系统整体迁出主包
- [v0.8.2](CHANGELOG/v0.8.2.md) — 2026-10-01 — 本次为插件化拆分（架构级变更）
- [v0.8.1](CHANGELOG/v0.8.1.md) — 2026-09-29 — 本版本含破坏性更名
- [v0.8.0](CHANGELOG/v0.8.0.md) — 2026-09-29 — 本版本为破坏性重构
- [v0.7.0](CHANGELOG/v0.7.0.md) — 2026-09-18 — models/plugin_config.py —— PluginConfig（pydantic v2 配置模型）
- [v0.6.0](CHANGELOG/v0.6.0.md) — 2026-09-18 — 插件配置化建会话（config.yaml + main.py create_pi_factory）
- [v0.5.4](CHANGELOG/v0.5.4.md) — 2026-09-17 — pi_bridge 依赖下限提到 >=0.6.0
- [v0.5.3](CHANGELOG/v0.5.3.md) — 2026-09-17 — 插件命令被当作普通对话、机器人重复回复
- [v0.5.2](CHANGELOG/v0.5.2.md) — 2026-09-16 — close_sessions 关闭流程重构
- [v0.5.1](CHANGELOG/v0.5.1.md) — 2026-09-16 — PiSessionManager 高并发用例
- [v0.5.0](CHANGELOG/v0.5.0.md) — 2026-09-16 — core/pi_session_manager.py — PiSessionManager
- [v0.4.0](CHANGELOG/v0.4.0.md) — 2026-09-16 — 新工具 delete_qq_message
- [v0.3.3](CHANGELOG/v0.3.3.md) — 2026-09-15 — PiClient.is_streaming 只读属性
- [v0.3.2](CHANGELOG/v0.3.2.md) — 2026-09-15 — 插件入口类改名为 MiaoLiBot
- [v0.3.1](CHANGELOG/v0.3.1.md) — 2026-09-15 — errors/ 异常模块
- [v0.3.0](CHANGELOG/v0.3.0.md) — 2026-09-14 — 消息段解析扩展
- [v0.2.0](CHANGELOG/v0.2.0.md) — 2026-09-13 — message 正文解析接入主流程
- [v0.1.1](CHANGELOG/v0.1.1.md) — 2026-09-13 — 重构中间态（WIP）版本：责任链节点全面改名，message 解析尚未接入主流程
- [v0.1.0](CHANGELOG/v0.1.0.md) — 2026-09-12 — 初始提交 de11062

## 历史提交链接

早期版本（拆分前）在 CHANGELOG 里用链接定义指向 GitHub 的 commit / compare，
现作为提交哈希的记录保留：

- `0.5.2` — https://github.com/lyt2011/miaoli_bot/compare/d1863eb...main
- `0.5.1` — https://github.com/lyt2011/miaoli_bot/compare/5b4140b...main
- `0.5.0` — https://github.com/lyt2011/miaoli_bot/compare/50a3b2e...main
- `0.4.0` — https://github.com/lyt2011/miaoli_bot/commit/50a3b2e
- `0.3.3` — https://github.com/lyt2011/miaoli_bot/compare/f612505...main
- `0.3.2` — https://github.com/lyt2011/miaoli_bot/compare/4ffdf61...f612505
- `0.3.1` — https://github.com/lyt2011/miaoli_bot/compare/ebb8d53...4ffdf61
- `0.3.0` — https://github.com/lyt2011/miaoli_bot/commit/ebb8d53
- `0.2.0` — https://github.com/lyt2011/miaoli_bot/compare/e610876...55cb08f
- `0.1.1` — https://github.com/lyt2011/miaoli_bot/compare/de11062...e610876
- `0.1.0` — https://github.com/lyt2011/miaoli_bot/commit/de11062
