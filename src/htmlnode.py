class HTMLNode():
    def __init__(self, tag: str = None, value: str = None, children: list[object] = None, props: dict[str: str] = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self) -> str:
        result = ""
        if not self.props:
            return result
        
        for i in self.props:
            result += f'{i}="{self.props[i]}"'
            result += " "
        return result[:-1]

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag: str, value: str, props: dict = None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if not self.value:
            raise ValueError("no value was passed in")
        if not self.tag:
            return self.value
        if self.props:
            return f"<{self.tag} {self.props_to_html()}>{self.value}</{self.tag}>"
        return f"<{self.tag}>{self.value}</{self.tag}>"


    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.props})"


class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list[object], props: dict[str, str] = None):
        super().__init__(tag, None, children, props)


    def to_html(self):
        if not self.tag:
            raise ValueError("no tag was passed in")
        if not self.children:
            raise ValueError("no values for children")

        result = f"<{self.tag}>"
        for child in self.children:
            result += child.to_html()

        return result + f"</{self.tag}>"

