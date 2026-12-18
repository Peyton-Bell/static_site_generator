import unittest
from textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)

        self.assertEqual(node, node2)

    def test_url_default_value(self):
        node = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node.url, None)

    def test_different_text_types(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_different_text(self):
        node = TextNode("Luke...", TextType.BOLD)
        node2 = TextNode("I'm your father", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_different_url_values(self):
        node = TextNode("This is a text node", TextType.BOLD, "url1")
        node2 = TextNode("This is a text node", TextType.BOLD, "url2")
        self.assertNotEqual(node, node2)



if __name__ == "__main__":
    unittest.main()