import unittest
from htmlnode import HTMLNode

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
