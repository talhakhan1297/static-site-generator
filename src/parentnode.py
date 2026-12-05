from src.htmlnode import HTMLNode


class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list[HTMLNode], props: dict[str, str] | None = None) -> None:
        super().__init__(tag, None, children, props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("Tag is missing")

        if self.children is None or len(self.children) == 0:
            raise ValueError("Child nodes are missing")

        html_cildren = []
        for child in self.children:
            html_cildren.append(child.to_html())

        return f"<{self.tag}{self.props_to_html()}>{"".join(html_cildren)}</{self.tag}>"
