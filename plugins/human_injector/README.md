# Human Injector

把「会一直存在、直到主动撤销」的上下文片段渲染成一条 `HumanMessage`，每轮追加到 `messages` 末尾。

跟 `prompts` 那条路并行但互不相干：`prompts` 服务系统提示词（要排序、由 `prompt_builder` 拼进 `messages[0]`），这里服务用户消息（不排序、固定一条、每轮替换）。

## 用法

```python
from human_injector.api	import inject_human

undo = inject_human("account", "群号：1046279455，我是群里的「杂鱼」", thread_id)
...
undo()  # 不调用就一直生效
```

`name` 是标签名，`content` 是内容，`thread_id` 是会话键：同一个 `name` 在不同会话下是两条独立记录，各自渲染、各自撤销，别的会话看不到。两者都相同才删除：同一个 `name` 被后注入的覆盖后，先注入那次的 `undo` 自动失效（按值判等，覆盖即替换，没有栈）。

## 渲染

```xml
<account>
群号：1046279455，我是群里的「杂鱼」
</account>
<memes>
可用表情：猫猫头、蹲墙角
</memes>
```

段间换行，顺序即字典插入序；整段作为一条 `HumanMessage` 的内容，消息 id 固定为 `injected-human`。

## 节点

| 节点 | 事件 | 优先级 | 行为 |
|---|---|---|---|
| `injections_reader` | `ON_BEFORE_REQUEST` | `MEDIUM` | 按 id 摘掉上一轮注入的消息，表非空则重新渲染一条追加到末尾 |

`MEDIUM`(10) 的选择：必须排在 `compact_if_need` 的 `HIGH`(100) 之后，注入内容才不会被压缩吃掉；跟 `build_prompt` 的 `NORMAL`(0) 谁先都行 —— 节点读到的视图里已经有系统消息，`Overwrite` 会原样带回。

## 生命周期

- 插件 `on_load` 在共享容器里建 `defaultdict(dict)`（`Dict[thread_id, Dict[name, content]]`，按会话分层），并把节点注册到 `ON_BEFORE_REQUEST`；`on_close` 两样都撤销。
- 注入条目是**常驻**的：不 `undo` 就一直渲染。谁注入谁负责撤销 —— 插件级注入收进自己的 `undo_list`，临时注入自己持有 undo、用完调用。
- 表为空时也返回 `Overwrite`，把上一轮那条摘掉；`messages` 为空则直接跳过（`input_to_messages` 每轮都会先放一条，实际不会空）。

## 注意

- 消息 id `injected-human` 会进 checkpoint，上线后不要再改 —— 改了以后历史里旧 id 的注入消息认不出来，会一直留在上下文里。
- 不做 XML 转义，`content` 里带 `<` 或 `&` 会破坏段边界，注入方自己保证内容干净。
