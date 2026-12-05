from enum import Enum
from src.leafnode import LeafNode


class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "IMAGE"


class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str | None = None) -> None:
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other: TextNode) -> bool:
        return self.text == other.text and self.text_type == other.text_type and self.url == other.url

    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"


def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    match(text_node.text_type):
        case TextType.TEXT:
            return LeafNode(None, text_node.text)
        case TextType.BOLD:
            return LeafNode("b", text_node.text)
        case TextType.ITALIC:
            return LeafNode("i", text_node.text)
        case TextType.CODE:
            return LeafNode("code", text_node.text)
        case TextType.LINK:
            return LeafNode("a", text_node.text, props={"href": text_node.url})
        case TextType.IMAGE:
            return LeafNode("img", "", props={"alt": text_node.text, "src": text_node.url})
        case _:
            raise Exception("Invalid Text Type")


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    newlist = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            newlist.append(node)
        elif delimiter not in node.text:
            raise Exception("Invalid delimiter provided")
        else:
            splt = node.text.split(delimiter)
            for chunk in splt:
                if f"{delimiter}{chunk}{delimiter}" in node.text:
                    newlist.append(TextNode(chunk, text_type))
                else:
                    newlist.append(TextNode(chunk, TextType.TEXT))

    return newlist
