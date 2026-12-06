import unittest

from block_markdown import markdown_to_blocks, block_to_block_type, BlockType

class TestBlockMarkdown(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    
    def test_excessive_newlines(self):
        md = """
This is the first block


This is the second block

And this is the third block,
with two sentences
"""
        
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, [
            "This is the first block",
            "This is the second block",
            "And this is the third block,\nwith two sentences",
        ])

    def test_h0(self):
        h0 = "#Invalid"
        self.assertEqual(block_to_block_type(h0), BlockType.PARAGRAPH)
    
    def test_h1(self):
        h1 = "# Heading 1"
        self.assertEqual(block_to_block_type(h1), BlockType.HEADING)
    
    def test_h2(self):
        h2 = "## Heading 2"
        self.assertEqual(block_to_block_type(h2), BlockType.HEADING)
    
    def test_h3(self):
        h3 = "### Heading 3"
        self.assertEqual(block_to_block_type(h3), BlockType.HEADING)
    
    def test_h4(self):
        h4 = "#### Heading 4"
        self.assertEqual(block_to_block_type(h4), BlockType.HEADING)
    
    def test_h5(self):
        h5 = "##### Heading 5"
        self.assertEqual(block_to_block_type(h5), BlockType.HEADING)

    def test_h6(self):
        h6 = "###### Heading 6"
        self.assertEqual(block_to_block_type(h6), BlockType.HEADING)
    
    def test_h7(self):
        h7 = "####### Invalid"
        self.assertEqual(block_to_block_type(h7), BlockType.PARAGRAPH)
    
    def test_code(self):
        code = """```
print("Hello World!")
```"""
        self.assertEqual(block_to_block_type(code), BlockType.CODE)
    
    def test_invalid_code(self):
        code = """```fake code
```"""
        self.assertEqual(block_to_block_type(code), BlockType.PARAGRAPH)
    
    def test_quote(self):
        quote = """> I've been reading books of old
> the legends and the myths
> The testament's been told"""
        self.assertEqual(block_to_block_type(quote), BlockType.QUOTE)

    def test_invalid_quote(self):
        quote = """> This is a fake quote
because of this line"""
        self.assertEqual(block_to_block_type(quote), BlockType.PARAGRAPH)
    
    def test_unordered_list(self):
        list = """- item 1
- item 2"""
        self.assertEqual(block_to_block_type(list), BlockType.UNORDERED_LIST)
    
    def test_invalid_unordered_list(self):
        list = """-item1
- item 2"""
        self.assertEqual(block_to_block_type(list), BlockType.PARAGRAPH)
    
    def test_ordered_list(self):
        list = """1. item 1
2. item 2"""
        self.assertEqual(block_to_block_type(list), BlockType.ORDERED_LIST)

    def test_invalid_ordered_list(self):
        list = """1. this list is invalid
3. because its not ordered properly"""
        self.assertEqual(block_to_block_type(list), BlockType.PARAGRAPH)