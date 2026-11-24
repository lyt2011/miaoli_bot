from miaoli_bot.api	import store_recall

from ..consts	import INJECTIONS

from typing	import Callable


def inject_human(name: str, content: str) -> Callable[[], None]:
	
	"""注入 human 信息"""
	
	injections = store_recall(INJECTIONS)
	
	# name & content 完全一样才删除
	def undo() -> None:
		if injections.get(name) == content:
			del injections[name]
	
	injections[name] = content
	
	return undo
