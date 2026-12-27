import unittest
from textnode import TextType, TextNode
from split_delimiter import split_nodes_delimiter

class TestSplitDelimiter(unittest.TestCase):

    def test_no_delimeter(self):
        node = TextNode("This is the no delimiter test", TextType.TEXT)
        old_nodes = [node]
        with self.assertRaisesRegex(Exception, "delimiter not in text"):
            split_nodes_delimiter(old_nodes, None, TextType.TEXT)

    def test_text_type_not_text(self):
        node = TextNode("**This is bold text**", TextType.BOLD)
        old_nodes = [node]
        result = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        answer = [node]
        self.assertEqual(result, answer)

    def test_code_delimiter(self):
        node = TextNode("This is a node with a `code block` text", TextType.TEXT)
        old_nodes = [node]
        result = split_nodes_delimiter(old_nodes, "`", TextType.CODE)
        answer = [
            TextNode("This is a node with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" text", TextType.TEXT)
        ]
        self.assertEqual(result, answer)

    def test_bold_delimiter(self):
        node = TextNode("This is a node with some **bold** text", TextType.TEXT)
        old_nodes = [node]
        result = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        answer = [
            TextNode("This is a node with some ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT)
        ]
        self.assertEqual(result, answer)

    def test_italic_delimiter(self):
        node = TextNode("This is a node with some _italic_ text", TextType.TEXT)
        old_nodes = [node]
        result = split_nodes_delimiter(old_nodes, "_", TextType.ITALIC)
        answer = [
            TextNode("This is a node with some ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" text", TextType.TEXT)
        ]
        self.assertEqual(result, answer)

    def test_non_text_node(self):
        node = TextNode("non text node test", TextType.BOLD)
        node_list = [node]
        answer = [
            TextNode("non text node test", TextType.BOLD)
        ]
        result = split_nodes_delimiter(node_list, "**", TextType.BOLD)
        self.assertEqual(result, answer)

    def test_multiple_delimited_sections(self):
        node = TextNode("This is the **first** bold word and this is the **second** bold word", TextType.TEXT)
        node_list = [node]
        answer = [
            TextNode("This is the ", TextType.TEXT),
            TextNode("first", TextType.BOLD),
            TextNode(" bold word and this is the ", TextType.TEXT),
            TextNode("second", TextType.BOLD),
            TextNode(" bold word", TextType.TEXT)
        ]
        result = split_nodes_delimiter(node_list, "**", TextType.BOLD)
        self.assertEqual(result, answer)

