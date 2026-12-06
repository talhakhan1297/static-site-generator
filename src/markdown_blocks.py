from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown: str) -> list[str]:
    mkblocks = markdown.split("\n\n")
    blocks = []

    for block in mkblocks:
        blk = block.strip()

        if blk != "":
            blocks.append(blk)
    return blocks


def block_to_block_type(markdown_block: str) -> BlockType:
    if len(markdown_block) == 0:
        raise Exception("Invalid input: Empty block")

    if is_heading(markdown_block):
        return BlockType.HEADING
    elif is_code(markdown_block):
        return BlockType.CODE
    elif is_quote(markdown_block):
        return BlockType.QUOTE
    elif is_uolist(markdown_block):
        return BlockType.UNORDERED_LIST
    elif is_olist(markdown_block):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH


def is_heading(markdown_block: str) -> bool:
    return markdown_block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### "))


def is_code(markdown_block: str) -> bool:
    lines = markdown_block.split("\n")
    return len(lines) > 1 and lines[0].startswith("```") and lines[-1].startswith("```")


def is_quote(markdown_block: str) -> bool:
    lines = markdown_block.split("\n")
    if markdown_block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return False
        return True
    return False


def is_uolist(markdown_block: str) -> bool:
    lines = markdown_block.split("\n")
    if markdown_block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return False
        return True
    return False


def is_olist(markdown_block: str) -> bool:
    if not markdown_block.startswith("1. "):
        return False

    lines = markdown_block.splitlines()
    for index in range(len(lines)):
        line = lines[index]
        if not line.startswith(f"{index + 1}. "):
            return False
    return True
