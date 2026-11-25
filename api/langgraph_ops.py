from langgraph.config	import get_config

from contextlib	import suppress
from typing		import Optional


def get_thread_id() -> Optional[str]:
	
	"""获取当前节点环境的 thread_id"""
	
	with suppress(RuntimeError):
		return get_config()["configurable"]["thread_id"]
	
	return None
