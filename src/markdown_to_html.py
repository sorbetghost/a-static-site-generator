from textnode import text_node_to_html_node, TextNode, TextType

from htmlnode import HTMLNode, ParentNode, LeafNode

from block_markdown import markdown_to_blocks, block_to_block_type, BlockType

from inline_markdown import text_to_textnodes

import re

def markdown_to_html(markdown: str) -> HTMLNode:
    # spliting markdown into blocks
    blocks = markdown_to_blocks(markdown)
    children = []

    for block in blocks:
        # we first determine what type of block it is
        block_type = block_to_block_type(block)

        # then, based on the blocktype, we create appropriate HTMLNodes
        match block_type:
            case BlockType.PARAGRAPH:
                child = paragraph_to_html(block)
                children.append(child)
            
            case BlockType.HEADING:
                child = heading_to_html(block)
                children.append(child)
            
            case BlockType.CODE:
                child = code_to_html(block)
                children.append(child)

            case BlockType.QUOTE:
                child = quote_to_html(block)
                children.append(child)
            
            case BlockType.UNORDERED_LIST:
                child = unordered_list_to_html(block)
                children.append(child)
            
            case BlockType.ORDERED_LIST:
                child = ordered_list_to_html(block)
                children.append(child)
            
            case _:
                raise Exception("error: invalid block type")
    
    final_html = ParentNode("div", children)

    return final_html

def text_to_children(text: str) -> list[LeafNode]:
    text_nodes = text_to_textnodes(text)
    leaf_nodes = []

    for node in text_nodes:
        leaf_nodes.append(text_node_to_html_node(node))
    
    return leaf_nodes

def paragraph_to_html(paragraph: str) -> ParentNode:
    # we already know that the tag is p
    new_paragraph = paragraph.strip().replace("\n", " ")

    children = text_to_children(new_paragraph)

    parent = ParentNode("p", children)
    
    return parent

def heading_to_html(heading: str):
    # we have to count the number of #s at the start of the block
    heading_number = 0

    for char in heading:
        if char == "#":
            heading_number += 1
        else:
            break
    
    if heading_number + 1 >= len(heading): # this is checking if there is any text after the heading
        raise ValueError(f"invalid heading: {heading_number}")

    actual_heading = heading[heading_number+1:]

    children = text_to_children(actual_heading)

    parent = ParentNode(f"h{heading_number}", children)
        
    return parent
    
def code_to_html(code: str) -> ParentNode:
    # refrain from using .strip() as it removes any backticks in the code block as well (adverse side effect)
    # using the index method provides more certainty
    actual_code = code[4:-3] # removes the ticks that define a code block and the first newline
    text_node = TextNode(actual_code, TextType.CODE)
    children = [text_node_to_html_node(text_node)]

    parent = ParentNode("pre", children)
    
    return parent

def quote_to_html(quote: str) -> ParentNode:
    sections = quote.split(">")
    kept_sections = []
    
    for section in sections:
        if section != "":
            kept_sections.append(section.strip())
    
    new_quote = " ".join(kept_sections)

    children = text_to_children(new_quote)

    parent = ParentNode("blockquote", children)

    return parent

def unordered_list_to_html(unordered_list: str) -> ParentNode:
    sections = unordered_list.split("-")
    children = []

    for section in sections:
        if section != "":
            stripped = section.strip()
            node = text_to_children(stripped)
            children.append(ParentNode("li", node))
    
    parent = ParentNode("ul", children)

    return parent

def ordered_list_to_html(ordered_list: str) -> ParentNode:
    sections = re.split("[0-9]+", ordered_list)
    children = []

    for section in sections:
        if section != "":
            stripped = section.strip(". ").strip()
            node = text_to_children(stripped)
            children.append(ParentNode("li", node))
    
    parent = ParentNode("ol", children)

    return parent