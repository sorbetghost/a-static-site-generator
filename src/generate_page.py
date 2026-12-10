from extract_title import extract_title
from markdown_to_html import markdown_to_html

import os

def generate_page(from_path: str, template_path: str, dest_path: str):
    print(f"Generating page from {from_path} in {dest_path}, using {template_path}")

    with open(from_path, "r") as f:
        from_contents = f.read()
        f.close()
    
    with open(template_path, "r") as t:
        template_contents: str = t.read()
        t.close()
    
    html = markdown_to_html(from_contents).to_html()
    title = extract_title(from_contents)

    temp = template_contents.replace('{{ Title }}', title)
    final = temp.replace("{{ Content }}", html)

    
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "x") as d:
        d.write(final)
        d.close()