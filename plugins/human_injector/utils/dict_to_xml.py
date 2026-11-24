from typing	import Dict


def dict_to_xml(data: Dict[str, str]) -> str:
	
	"""把注入表渲染成 xml 片段 顺序即字典插入序"""
	
	return "\n".join(f"<{name}>\n{content}\n</{name}>" for name, content in data.items())
