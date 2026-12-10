from block_markdown import markdown_to_blocks

def extract_title(markdown: str) -> str:
    blocks = markdown_to_blocks(markdown)

    title = blocks[0]

    if not title.startswith("# "):
        raise Exception("invalid markdown: no h1 title found")
    
    return title.lstrip("# ")