from langchain_core.messages	import HumanMessage

from langgraph.runtime	import Runtime
from langgraph.types	import Overwrite

from miaoli_bot.api		import get_thread_id, store_recall
from miaoli_bot.models	import GraphRuntimeContext, GraphState

from ..utils	import dict_to_xml
from ..consts	import INJECTED_HUMAN_ID, INJECTIONS

from typing	import Any, Dict, Optional


async def injections_reader(state: GraphState, runtime: Runtime[GraphRuntimeContext]) -> Optional[Dict[str, Any]]:
	
	"""把注入表拼成一条 HumanMessage 追加进 messages"""
	
	thread_id	= get_thread_id()
	injections	= store_recall(INJECTIONS)[thread_id]
	
	# 没有 messages 跳过
	messages = state.get("messages", [])
	if not messages:
		return None
	
	# 过滤上一轮注入的 HumanMessage
	messages = [ctx for ctx in messages if ctx.id != INJECTED_HUMAN_ID]
	
	# 构建注入信息并添加到末尾 没有则跳过本轮注入
	if content := dict_to_xml(injections):
		messages.append(HumanMessage(id=INJECTED_HUMAN_ID, content=content))
	
	return {"messages": Overwrite(messages)}

