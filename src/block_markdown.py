from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(block: str) -> BlockType:
    # headings -> start with 1-6 #, followed by a space
    if block.startswith("#"): # first, we have to check if the first character is even #
        for i in range(1, min(7, len(block))): # the min() function is important as it prevents an IndexError from occuring for blocks shorter than 7 characters  
            # next, we check if the following character is a space
            if block[i] == " ":
                return BlockType.HEADING
            if block[i] != "#":
                break

    # code -> start with ```\n and end with ```, and line breaks count as one character
    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE

    # quotes -> EVERY LINE must start with >
    if block.startswith(">"):
        lines = block.split("\n")

        for i in range(len(lines)):
            if not lines[i].startswith(">"): # if it does not start with >, just break out of the loop
                break
            
            if i == len(lines) - 1: # if it makes it to the end, then it must be a quote
                return BlockType.QUOTE
                
    # underordered lists -> EVERY LINE must start with -, followed by a space
    if block.startswith("- "):
        lines = block.split("\n")

        for i in range(len(lines)):
            if not lines[i].startswith("- "):
                break

            if i == len(lines) - 1:
                return BlockType.UNORDERED_LIST
        
    # ordered lists -> EVERY LINE must start with a number followed by .
    if block.startswith("1. "):
        lines = block.split("\n")

        for i in range(len(lines)):
            if not lines[i].startswith(f"{i+1}. "):
                break

            if i == len(lines) - 1:
                return BlockType.ORDERED_LIST
    
    return BlockType.PARAGRAPH

def markdown_to_blocks(markdown: str) -> list[str]:
    # since each block is separated only by one line, ie 2 newlines (\n\n)
    blocks = markdown.split("\n\n")
    final_blocks = []

    for block in blocks:
        formatted_block = block.strip()
        
        if formatted_block != "\n" and formatted_block != "": #gets rid of unnecessary newlines
            final_blocks.append(formatted_block)
    
    return final_blocks