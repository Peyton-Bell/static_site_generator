from enum import Enum
from htmlnode import LeafNode

class TextType(Enum):
    TEXT = "plain text"
    BOLD = "bold text"
    ITALIC = "italic text"
    CODE = "code text"
    LINKS = "link"
    IMAGES = "image link"

class TextNode():
    def __init__(self, text: str, text_type: Enum, url: str = None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other_node: "TextNode"):
        return self.text == other_node.text and self.text_type == other_node.text_type and self.url == other_node.url

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"

    def text_node_to_html_node(text_node: TextNode) -> LeafNode:
        if text_node.text_type == TextType.TEXT:
            return LeafNode(None, text_node.text)
        elif text_node.text_type == TextType.BOLD:
            return LeafNode("b", text_node.text)
        elif text_node.text_type == TextType.ITALIC:
            return LeafNode("i", text_node.text)
        elif text_node.text_type == TextType.CODE:
            return LeafNode("code", text_node.text)
        elif text_node.text_type == TextType.LINKS:
            return LeafNode(
                "a", 
                text_node.text, 
                {
                    "href": text_node.url
                })
        elif text_node.text_type == TextType.IMAGES:
            return LeafNode(
                "img", 
                "", 
                {
                    "src": text_node.url,
                    "alt": text_node.text
                })
        else:
            raise Exception("invalid text type")