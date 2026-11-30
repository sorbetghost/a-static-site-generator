import unittest

from textnode import TextNode, TextType

from inline_markdown import split_node_delimiter, extract_markdown_links, extract_markdown_images, split_node_image, split_node_link, text_to_textnodes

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

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)
    
    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is a text with a link [to boot dev](https://boot.dev)"
        )
        self.assertListEqual([("to boot dev", "https://boot.dev")], matches
        )
    
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_node_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )
    
    def test_split_links(self):
        node = TextNode(
        "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
        TextType.TEXT,
        )
        new_nodes = split_node_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev")
            ],
            new_nodes
        )
    
    def test_split_three_images(self):
        node = TextNode(
            "This is text with one ![image](https://i.imgur.com/zjjcJKZ.png), two ![second image](https://i.imgur.com/3elNhQu.png), and three ![third image](https://i.imgur.com)",
            TextType.TEXT,
        )
        new_nodes = split_node_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with one ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(", two ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
                TextNode(", and three ", TextType.TEXT),
                TextNode("third image", TextType.IMAGE, "https://i.imgur.com")
            ],
            new_nodes
        )
    
    def test_polar_images(self):
        node = TextNode("![image](image) and ![another image](another image)", TextType.TEXT)
        new_nodes = split_node_image([node])
        self.assertListEqual(new_nodes, [
            TextNode("image", TextType.IMAGE, "image"),
            TextNode(" and ", TextType.TEXT),
            TextNode("another image", TextType.IMAGE, "another image")
        ])
    
    def test_text_after_image(self):
        node = TextNode("1 ![image](image) 2", TextType.TEXT)
        new_nodes = split_node_image([node])
        self.assertListEqual(new_nodes, [
            TextNode("1 ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "image"),
            TextNode(" 2", TextType.TEXT)
        ])

    def test_text_to_textnode(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        result = text_to_textnodes(text)
        self.assertListEqual(result, [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ])
    
    def test_btb_images(self):
        text = "These are some **important** images: ![image1](image1)![image2](image2)."
        result = text_to_textnodes(text)
        self.assertListEqual(result, [
            TextNode("These are some ", TextType.TEXT),
            TextNode("important", TextType.BOLD),
            TextNode(" images: ", TextType.TEXT),
            TextNode("image1", TextType.IMAGE, "image1"),
            TextNode("image2", TextType.IMAGE, "image2"),
            TextNode(".", TextType.TEXT)
        ])

if __name__ == "__main__":
    unittest.main()