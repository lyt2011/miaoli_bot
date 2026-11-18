from langgraph.runtime	import Runtime

from miaoli_bot.models	import GraphRuntimeContext, GraphState

from ..consts	import OP_PROMPT

from typing	import Any, Dict


async def inject_output_protocol(state: GraphState, runtime: Runtime[GraphRuntimeContext]) -> Dict[str, Any]:
	
	"""注入输出协议提示词"""
	
	return {"prompts": {"output-protocol": OP_PROMPT}}
