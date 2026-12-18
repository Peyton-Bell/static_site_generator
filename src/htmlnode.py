class HTMLNode():
    def __init__(self, tag: str = None, value: str = None, children: list[str] = None, props: dict[str: str] = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self) -> str:
        result = ""
        if self.props is None:
            return result
        
        for i in self.props:
            result += f'{i}="{self.props[i]}"'
            result += " "
        return result[:-1]

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"
