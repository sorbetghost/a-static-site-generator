i'm lowk geeking out holy shitbr

the core idea: we want to turn a simple <u>markdown</u> file into an **entire website**.
- this can be done because markdown has many of the things that allow a website to become a website.
	- such as the ability to add links, images, paragraphs, code, quotes and headings
- all we have to do, is convert the markdown into a single ParentNode (which is easier said than done).

### blocks:
- first, we convert our markdown text into blocks.
- these blocks can be classified in different ways, depending on what they each start with.
	- headers start with '#', going up to a total of 6 '#'s, and is followed by a space. 
	- code starts with three backticks, followed by a newline, and ends with three more backticks.
	- for quotes, <u>every</u> line must start with a '>'
	- similarly, for both ordered and unordered lists, <u>every</u> line must start with '{int}. ' or '- ' respectively. **(take note of the space)**
- in our static-site-generator, each block is separated by a line. (or 2 newlines)

```python
def markdown_to_blocks(markdown: str) -> list[str]:
# since each block is separated only by one line, ie 2 newlines (\n\n)
	blocks = markdown.split("\n\n")
	final_blocks = []
	for block in blocks:
		formatted_block = block.strip()
	
		if formatted_block != "\n" and formatted_block != "": #gets rid of unnecessary newlines
			final_blocks.append(formatted_block)
	
	return final_blocks
```

### inline
- after blocks, we know have to take care of what's within the blocks, which is also known as **inline markdown**.
- like block markdown, inline markdown can be classified in different ways as well
	- images are represented by ![]()
	- links are represented by []()
	- **bold** works are enclosed by **
	- *italicized* words are enclosed by _
	- code is enclosed by a single backtick (for inline markdown)

```python
def text_to_textnodes(text: str) -> list[TextNode]:

	original = TextNode(text, TextType.TEXT)
	bold = split_node_delimiter([original], "**", TextType.BOLD)
	italics = split_node_delimiter(bold, "_", TextType.ITALIC)
	code = split_node_delimiter(italics, "`", TextType.CODE)
	images = split_node_image(code)
	final = split_node_link(images)
	
	return final
```

- this code essentially runs the **text** block (do not confuse as this being a paragraph, it may or may not be) through all these different filters to get something that looks like that:

```python
[
	TextNode("Normal text", TextType.TEXT),
	TextNode("Bold text", TextType.BOLD),
	TextNode("Italicized text", TextType.ITALIC),
	TextNode("Code", TextType.Code),
	TextNode(image_alt, TextType.IMAGE, image_link),
	TextNode(link_text, TextType.LINK, link),
]
```

- now, we convert each TextNode into an HTMLNode with the following function:

```python
def text_node_to_html_node(text_node: TextNode) -> LeafNode:
	
	match text_node.text_type:
	
		case TextType.TEXT:
			return LeafNode(None, text_node.text)
		
		case TextType.BOLD:
			return LeafNode("b", text_node.text)
		
		case TextType.ITALIC:
			return LeafNode("i", text_node.text)
		
		case TextType.CODE:
			return LeafNode("code", text_node.text)
		
		case TextType.LINK:
			return LeafNode("a", text_node.text, {"href": text_node.url})
		
		case TextType.IMAGE:
			return LeafNode("img", "", {"src": text_node.url, "alt": text_node.text})
		
		case _:
			raise Exception("invalid text type")
```

- and this will yield us the following result, using a small helper function (as shown below)

```python
def text_to_children(text: str) -> list[LeafNode]:
	text_nodes = text_to_textnodes(text)
	leaf_nodes = []
	for node in text_nodes:
		leaf_nodes.append(text_node_to_html_node(node))
		
	return leaf_nodes

[
	LeafNode(None, "Normal text"),
	LeafNode("b", "Bold text"),
	LeafNode("i", "Italicized text"),
	LeafNode("code", "Code"),
	LeafNode("a", "image_alt", {"href": "image_link"}),
	LeafNode("img", "", {"src": "link", "alt": "link_text"}),
]
```

- note that for the lists, they may not be LeafNodes, but ParentNodes instead, as they are capable of having more inline markdown within them.
### blocks and inline markdown combined
- after all this processing, we still have to remember to create a ParentNode for this block, which is done in the individual block type functions.

```python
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
```

- afterwards, its a matter of rinsing and repeating for the other blocks in the markdown, and appending them to the children's list, before finally creating the Adam of ParentNodes. (like the first human, get it)