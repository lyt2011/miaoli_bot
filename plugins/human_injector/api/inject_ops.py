from miaoli_bot.api	import store_recall

from ..consts	import INJECTIONS

from typing	import Callable


def inject_human(name: str, content: str, thread_id: str) -> Callable[[], None]:
	
	"""注入 human 信息"""
	
	# 懒得过度防御随便写个断言
	assert isinstance(content, str)
	assert isinstance(thread_id, str)
	
	injections = store_recall(INJECTIONS)
	
	# name & content 完全一样才删除
	def undo() -> None:
		if injections[thread_id].get(name) == content:
			del injections[thread_id][name]
	
	injections[thread_id][name] = content
	
	return undo
