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

