import os

from markdown_blocks import extract_title, markdown_to_html_node


def generate_page(from_path: str, template_path: str, dest_path: str):
    print(
        f"Generating page from {from_path} to {dest_path} using {template_path}"
    )

    with open(from_path, "r") as ffile:
        from_file_contents = ffile.read()

    with open(template_path, "r") as tfile:
        from_template_path = tfile.read()

    html = markdown_to_html_node(from_file_contents).to_html()
    title = extract_title(from_file_contents)

    full_html = from_template_path.replace(
        "{{ Title }}", title).replace("{{ Content }}", html)

    dest_dir = "/".join(dest_path.split("/")[:-1])
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)

    with open(dest_path, "w") as dfile:
        dfile.write(full_html)
