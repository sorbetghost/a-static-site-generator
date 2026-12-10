import unittest

from markdown_to_html import markdown_to_html

class Test_Markdown_To_HTML(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )
    
    def test_heading(self):
        md = """
###### Heading 6

This is just some filler text
"""

        node = markdown_to_html(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h6>Heading 6</h6><p>This is just some filler text</p></div>"
        )
    
    def test_quote_block(self):
        md = """
> This is some fire quote
> Et tu, Brutus

Line goes hard fr
"""
        
        node = markdown_to_html(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is some fire quote Et tu, Brutus</blockquote><p>Line goes hard fr</p></div>"
        )
    
    def test_unordered_list(self):
        md = """
This is my `shopping` list

- Eggs
- Flour
"""

        node = markdown_to_html(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is my <code>shopping</code> list</p><ul><li>Eggs</li><li>Flour</li></ul></div>"
        )
    
    def test_ordered_list(self):
        md = """
This is my shopping list

1. Eggs
2. Flour
"""

        node = markdown_to_html(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is my shopping list</p><ol><li>Eggs</li><li>Flour</li></ol></div>"
        )