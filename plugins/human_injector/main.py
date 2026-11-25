from miaoli_bot.core	import PluginProtocol
from miaoli_bot.consts	import MEDIUM, ON_BEFORE_REQUEST
from miaoli_bot.api		import get_handler_registry, store_set

from .consts	import INJECTIONS
from .nodes		import injections_reader

from collections	import defaultdict


class HumanInjector(PluginProtocol):
	
	"""按名字持有注入内容 渲染成一条 human 消息常驻上下文"""
	
	def __init__(self, *args, **kwargs) -> None:
		super().__init__(*args, **kwargs)
		
		self.undo_list = []
	
	async def on_load(self) -> None:
		
		registry = get_handler_registry()
		
		# Dict[name, content] 由 api 层写入 渲染节点只读
		self.undo_list.append(store_set(INJECTIONS, defaultdict(dict)))
		
		# 必须晚于 compact_if_need（HIGH）否则注入内容会被压缩吃掉
		self.undo_list.append(registry.on(ON_BEFORE_REQUEST, injections_reader, priority=MEDIUM))
	
	async def on_close(self) -> None:
		
		for undo in self.undo_list:
			undo()
