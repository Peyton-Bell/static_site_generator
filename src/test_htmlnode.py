import unittest
from htmlnode import HTMLNode, LeafNode

class TestHtmlNode(unittest.TestCase):

    def test_props_to_html(self):
        props = {
            "href": "https://www.google.com",
            "target": "_blank",
            }
        answer = 'href="https://www.google.com" target="_blank"'
        
        htmlnode = HTMLNode("tag", "value", None, props)

        self.assertEqual(htmlnode.props_to_html(), answer)


    def test_empty_props_returns_empty_string(self):
        htmlnode = HTMLNode("<html>", "this is a test",)
        self.assertEqual(htmlnode.props_to_html(), "")

    def test_empty_dictionary_for_props(self):
        props = {}
        htmlnode = HTMLNode("tag", "value", None, props)

        self.assertEqual(htmlnode.props_to_html(), "")

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_link(self):
        props = {"href": "https://www.google.com"}
        node = LeafNode("a", "link", props)
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">link</a>' )

    def test_leaf_when_value_none(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_leaf_when_tag_none(self):
        node = LeafNode(None, "Red Rising is the best book ever made.")
        self.assertEqual(node.to_html(), "Red Rising is the best book ever made.")