from textnode import text_node_to_html_node, TextNode, TextType

from htmlnode import HTMLNode, ParentNode, LeafNode

from block_markdown import markdown_to_blocks, block_to_block_type, BlockType

from inline_markdown import text_to_textnodes

import re

def markdown_to_html(markdown: str) -> HTMLNode:
    # spliting markdown into blocks
    blocks = markdown_to_blocks(markdown)

    for block in blocks:
        # we first determine what type of block it is
        block_type = block_to_block_type(block)

        # then, based on the blocktype, we create appropriate HTMLNodes
        match block_type:
            case BlockType.PARAGRAPH:
                pass
            
            case BlockType.HEADING:
                pass

def text_to_children(text: str) -> list[LeafNode]:
    text_nodes = text_to_textnodes(text)
    leaf_nodes = []

    for node in text_nodes:
        leaf_nodes.append(text_node_to_html_node(node))
    
    return leaf_nodes

def paragraph_to_html(paragraph: str) -> ParentNode:
    # we already know that the tag is p
    new_paragraph = paragraph.replace("\n", " ") # removing the newlines and replacing them with spaces

    children = text_to_children(new_paragraph)

    parent = ParentNode("p", children)
    
    return parent

def heading_to_html(heading: str):
    # we have to count the number of #s at the start of the block
    heading_number = 0

    for i in range(0, min(7, len(heading))):
        if heading[i] == "#":
            heading_number += 1
        elif heading[i] == " ":
            break

    actual_heading = heading[heading_number+1:]

    children = text_to_children(actual_heading)

    parent = ParentNode(f"h{heading_number}", children)
        
    return parent
    
def code_to_html(code: str) -> ParentNode:
    actual_code = code.strip("`").strip() # removes the ticks and the newlines that define a code block
    text_node = TextNode(actual_code, TextType.CODE)
    children = [text_node_to_html_node(text_node)]

    parent = ParentNode("pre", children)
    
    return parent

def quote_to_html(quote: str) -> ParentNode:
    sections = quote.split(">")
    kept_sections = []
    
    for section in sections:
        if section != "":
            kept_sections.append(section.strip(" "))
    
    new_quote = "".join(kept_sections)

    children = text_to_children(new_quote)

    parent = ParentNode("blockquote", children)

    return parent

def unordered_list_to_html(unordered_list: str) -> ParentNode:
    sections = unordered_list.split("-")
    children = []

    for section in sections:
        if section != "":
            stripped = section.strip()
            temp_leaf = LeafNode("li", stripped)
            children.append(temp_leaf)
    
    parent = ParentNode("ul", children)

    return parent

def ordered_list_to_html(ordered_list: str) -> ParentNode:
    sections = re.split("[0-9]+", ordered_list)
    children = []

    for section in sections:
        if section != "":
            stripped = section.strip(". ").strip()
            temp_leaf = LeafNode("li", stripped)
            children.append(temp_leaf)
    
    parent = ParentNode("ol", children)

    return parent