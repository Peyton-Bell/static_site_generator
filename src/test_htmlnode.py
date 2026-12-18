import unittest
from htmlnode import HTMLNode

class TestHtmlNode(unittest.TestCase):

    def test_empty_props_returns_empty_string(self):
        htmlnode = HTMLNode("<html>", "this is a test",)
        self.assertEqual(htmlnode.props_to_html(), "")