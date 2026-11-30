from textnode import TextType, TextNode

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
            raise Exception("invalid markdown, formatted section not closed")

        # if the delimiter sits at the very start, or at the very end of the text, .split() returns an empty string
        for i in range(len(snippets)):
            if snippets[i] == "":
                continue
                
            if i % 2 == 0:
                split_nodes.append(TextNode(snippets[i], TextType.TEXT))
            else: # the string whose indexes are odd will always be the text we are concerned with
                split_nodes.append(TextNode(snippets[i], text_type))

        new_nodes.extend(split_nodes)
    
    return new_nodes
