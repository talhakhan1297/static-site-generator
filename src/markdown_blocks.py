def markdown_to_blocks(markdown: str) -> list[str]:
    mkblocks = markdown.split("\n\n")
    blocks = []

    for block in mkblocks:
        blk = block.strip()

        if blk != "":
            blocks.append(blk)
    return blocks
