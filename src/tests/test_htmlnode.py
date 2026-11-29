import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_props(self):
        props = {
        "href": "https://www.google.com",
        "target": "_blank",
    }
        node = HTMLNode("h1", "this is a title", props=props)
        formatted_str = node.props_to_html()
        self.assertEqual(formatted_str, ' href="https://www.google.com" target="_blank"')
    
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
    
    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"}) # testing different tags
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com">Click me!</a>',
        )

    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!") # testing what happens when there is no tag -> plain text only
    
    def test_to_html_with_children(self):
        child = LeafNode("span", "child")
        parent = ParentNode("div", [child])
        self.assertEqual(parent.to_html(), "<div><span>child</span></div>")
    
    def test_to_html_with_grandchildren(self):
        grandchild = LeafNode("b", "grandchild")
        child = ParentNode("span", [grandchild])
        parent = ParentNode("div", [child])
        self.assertEqual(
            parent.to_html(),
            "<div><span><b>grandchild</b></span></div>"
        )
    def test_to_html_many_children(self):
        parent = ParentNode(
            "p",
            [
                LeafNode("b", "bold"),
                LeafNode("i", "italic"),
                LeafNode(None, "normal text")
            ]
        )

        self.assertEqual(parent.to_html(), "<p><b>bold</b><i>italic</i>normal text</p>")
    

if __name__ == "__main__":
    unittest.main()
