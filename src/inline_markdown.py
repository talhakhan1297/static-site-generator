import re
from textnode import TextNode, TextType


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    newlist = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            newlist.append(node)
        else:
            splt = node.text.split(delimiter)
            if len(splt) % 2 == 0:
                raise ValueError(
                    "invalid markdown, formatted section not closed")
            for i in range(len(splt)):
                if splt[i] == "":
                    continue
                if i % 2 == 0:
                    newlist.append(TextNode(splt[i], TextType.TEXT))
                else:
                    newlist.append(TextNode(splt[i], text_type))

    return newlist


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for old_node in old_nodes:
        original_text = old_node.text

        if old_node.text_type != TextType.TEXT:
            if len(original_text) != 0:
                new_nodes.append(old_node)
            continue

        images = extract_markdown_images(original_text)

        if len(images) == 0:
            if len(original_text) != 0:
                new_nodes.append(old_node)
            continue

        text_to_split = original_text
        for img in images:
            image_alt = img[0]
            image_link = img[1]
            sections = text_to_split.split(f"![{image_alt}]({image_link})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown, image section not closed")
            if len(sections[0]) != 0:
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))
            text_to_split = sections[1]
        if text_to_split != "":
            new_nodes.append(TextNode(text_to_split, TextType.TEXT))

    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for old_node in old_nodes:
        original_text = old_node.text

        if old_node.text_type != TextType.TEXT:
            if len(original_text) != 0:
                new_nodes.append(old_node)
            continue

        links = extract_markdown_links(original_text)

        if len(links) == 0:
            if len(original_text) != 0:
                new_nodes.append(old_node)
            continue

        text_to_split = original_text
        for link in links:
            anchor_text = link[0]
            url = link[1]
            sections = text_to_split.split(f"[{anchor_text}]({url})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown, image section not closed")
            if len(sections[0]) != 0:
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(anchor_text, TextType.LINK, url))
            text_to_split = sections[1]
        if text_to_split != "":
            new_nodes.append(TextNode(text_to_split, TextType.TEXT))

    return new_nodes


def text_to_textnodes(text: str):
    italic_split = split_nodes_delimiter(
        [TextNode(text, TextType.TEXT)], "_", TextType.ITALIC)
    bold_split = split_nodes_delimiter(italic_split, "**", TextType.BOLD)
    code_split = split_nodes_delimiter(bold_split, "`", TextType.CODE)
    img_split = split_nodes_image(code_split)
    link_split = split_nodes_link(img_split)
    return link_split
