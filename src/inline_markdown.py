from textnode import TextType, TextNode

import re

def split_node_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list:
    new_nodes = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        
        # we are trying to deal with BOLD, ITALICISED text, as well as code
        split_nodes = []
        snippets = old_node.text.split(delimiter)

        # if a matching closing delimiter is not found, that means that the list contains a multiple of two strings
        if len(snippets) % 2 == 0:
            raise ValueError("invalid markdown, formatted section not closed")

        for i in range(len(snippets)):
            if snippets[i] == "": # if the delimiter sits at the very start, or at the very end of the text, .split() returns an empty string
                continue
                
            if i % 2 == 0:
                split_nodes.append(TextNode(snippets[i], TextType.TEXT))
            else: # the string whose indexes are odd will always be the text we are concerned with
                split_nodes.append(TextNode(snippets[i], text_type))

        new_nodes.extend(split_nodes)
    
    return new_nodes

def extract_markdown_images(text: str):
    # matching something that is preceded by ![ or ( and enclosed by ] and ) respectively
    images = re.findall(r"\!\[+(.*?)\]+\((.*?)\)", text) # this method returns a tuple
    return images

def extract_markdown_links(text: str):
    links = re.findall(r"\[+(.*?)\]+\((.*?)\)", text) # this method returns a tuple
    return links

def split_node_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue # exit out of the current for loop
        
        split_nodes = []
        original_text = old_node.text
        images = extract_markdown_images(original_text)

        if images == []:
            new_nodes.append(old_node) # if there are no images, just return the original TextNode
            continue # exit out of the current for loop
        
        for i in range(len(images)): # this for loop helps us deal with multiple images
            image_alt, image_link = images[i][0], images[i][1]

            snippets = original_text.split(f"![{image_alt}]({image_link})", maxsplit=1) # deal with one image at a time

            if len(snippets) != 2:
                raise ValueError("invalid markdown, image section not closed")

            if snippets[0] != "": # this means that the text came before the image
                split_nodes.append(TextNode(snippets[0], TextType.TEXT))
            
            split_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))
            
            original_text = snippets[1]
            
        if original_text != "":
            split_nodes.append(TextNode(original_text, TextType.TEXT)) # this is to do with a case where there is text after an image

        new_nodes.extend(split_nodes)
    
    return new_nodes

def split_node_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue # exit out of the current for loop

        split_nodes = []
        original_text = old_node.text
        links = extract_markdown_links(original_text)

        if links == []:
            new_nodes.append(old_node)
            continue
        
        for i in range(len(links)):
            link_text, actual_link = links[i][0], links[i][1]

            snippets = original_text.split(f"[{link_text}]({actual_link})", 1)

            if len(snippets) != 2:
                raise ValueError("invalid markdown, link section not closed")
            
            if snippets[0] != "":
                split_nodes.append(TextNode(snippets[0], TextType.TEXT))
            
            split_nodes.append(TextNode(link_text, TextType.LINK, actual_link))

            original_text = snippets[1]

        if original_text != "":
            split_nodes.append(TextNode(original_text, TextType.TEXT))

        new_nodes.extend(split_nodes)

    return new_nodes

def text_to_textnodes(text: str) -> list[TextNode]:
    original = TextNode(text, TextType.TEXT)
    bold = split_node_delimiter([original], "**", TextType.BOLD)
    italics = split_node_delimiter(bold, "_", TextType.ITALIC)
    code = split_node_delimiter(italics, "`", TextType.CODE)
    images = split_node_image(code)
    final = split_node_link(images)

    return final