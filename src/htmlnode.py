class HTMLNode():
    def __init__(self, tag: str = None, value: str = None, children: list[ParentNode] = None, props: dict = None) -> None:
        # tag: a string representing the HTML tag name (e.g. p, a, h1, etc)
        # value: a string representing the value of the HTML tag (e.g. the text inside a paragraph)
        # children: a list of HTMLNode objects representing the children of this node
        # props: a dictionary representing the attributes of the HTML tag
        
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("to_html method not implemented")
    
    def props_to_html(self):
        formatted_str = ""

        if self.props is None:
            return formatted_str
        
        for attr in self.props:
            formatted_str += f' {attr}="{self.props[attr]}"'
        
        return formatted_str
    
    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str | None, props: dict | None = None) -> None:
        super().__init__(tag = tag, value = value, children = None, props = props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError # all leaf nodes must have a value
        
        if self.tag is None:
            return self.value # return plain text if no tag
        
        if self.props is None:
            return f"<{self.tag}>{self.value}</{self.tag}>"
        else:
            return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>" # if self.props is not None, we have to remember to insert the attributes

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props}"


class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list[LeafNode], props: dict | None = None) -> None:
        super().__init__(tag = tag, value = None, children = children, props = props)
    
    def to_html(self) -> str:
        if self.tag is None:
           raise ValueError("invalid HTML: no tag")
        
        if self.children is None:
            raise ValueError("invalid HTML: no children")

        children_html_string = ""
        
        for children in self.children:
            children_html_string += children.to_html()
        
        return f"<{self.tag}>{children_html_string}</{self.tag}>"
    
    def __repr__(self):
        return f"ParentNode({self.tag}, children: {self.children}, {self.props})"