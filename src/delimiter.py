from textnode import TextType, TextNode

def split_node_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list:
    result = []

    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            result.append(node)
        
        # we are trying to deal with BOLD, ITALICISED text, as well as code
