import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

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

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_parent_no_tag_error(self):
        node = ParentNode(None, None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_parent_no_children_error(self):
        node = ParentNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_nested_parent_node(self):
        child_node = LeafNode("p", "grandchild")
        brother_node = ParentNode("article", [child_node])
        parent_node = ParentNode("div", [brother_node])
        
        self.assertEqual(
            parent_node.to_html(),
            "<div><article><p>grandchild</p></article></div>"
        )