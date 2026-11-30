import unittest

from textnode import TextNode, TextType

from inline_markdown import split_node_delimiter

class TestInlineMarkdown(unittest.TestCase):

    def test_bold_delimiter(self):
        node = TextNode("This is **BOLD** text", TextType.TEXT)
        result = split_node_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(result, [
            TextNode("This is ", TextType.TEXT),
            TextNode("BOLD", TextType.BOLD),
            TextNode(" text", TextType.TEXT)
        ])
    
    def test_italic_delimiter(self):
        node = TextNode("This is _ITALICISED_ text", TextType.TEXT)
        result = split_node_delimiter([node], "_", TextType.ITALIC)
        self.assertListEqual(result, [
            TextNode("This is ", TextType.TEXT),
            TextNode("ITALICISED", TextType.ITALIC),
            TextNode(" text", TextType.TEXT)
        ])
    
    def test_bold_and_italic_delimiter(self):
        node = TextNode("**bold** and _italic_", TextType.TEXT)
        new_nodes = split_node_delimiter([node], "**", TextType.BOLD)
        new_nodes = split_node_delimiter(new_nodes, "_", TextType.ITALIC)
        self.assertListEqual(new_nodes, [
            TextNode("bold", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC)
        ])
    
    def test_code_delimiter(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        result = split_node_delimiter([node], "`", TextType.CODE)
        self.assertListEqual(result, [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT)
        ])
    
    def test_delimiter(self): # this is for testing what happens when TextType is not TEXT
        node = TextNode("This should come back in one line", TextType.CODE)
        result = split_node_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(result, [node])
    
    def test_wrong_delimiter(self):
        node = TextNode("This is **BOLD text", TextType.TEXT)
        with self.assertRaises(Exception):
            split_node_delimiter([node], "**", TextType.ITALIC) # must be written in this way because the with statement serves as a context manager
    
    def test_multiple_nodes_bold(self):
        bold = TextNode("This is **BOLD** text, and this is **BOLDER** text", TextType.TEXT)
        
        result = split_node_delimiter([bold], "**", TextType.BOLD)
        self.assertListEqual(result, [
            TextNode("This is ", TextType.TEXT),
            TextNode("BOLD", TextType.BOLD),
            TextNode(" text, and this is ", TextType.TEXT),
            TextNode("BOLDER", TextType.BOLD),
            TextNode(" text", TextType.TEXT)
        ])

if __name__ == "__main__":
    unittest.main()