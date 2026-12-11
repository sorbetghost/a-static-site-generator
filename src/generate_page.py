from extract_title import extract_title
from markdown_to_html import markdown_to_html

import os

def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str) -> None:
    print(f"Generating page from {from_path} in {dest_path}, using {template_path}")

    with open(from_path, "r") as f:
        from_contents = f.read()
        f.close()
    
    with open(template_path, "r") as t:
        template_contents: str = t.read()
        t.close()
    
    html = markdown_to_html(from_contents).to_html()
    title = extract_title(from_contents)

    replace_title = template_contents.replace('{{ Title }}', title)
    replace_content = replace_title.replace("{{ Content }}", html)
    replace_href = replace_content.replace('href="/', f'href="{basepath}')
    replace_src = replace_href.replace('src="/', f'src="{basepath}')

    
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "x") as d:
        d.write(replace_src)
        d.close()
    
def generate_pages_recursive(from_path: str, template_path: str, dest_path: str, basepath: str) -> None:
    for item in os.listdir(from_path): # runnning from main.sh
        src = os.path.join(from_path, item)

        if src[-3:] ==".md":
            dst = os.path.join(dest_path, item)[:-2] + "html"
            generate_page(from_path=src, template_path=template_path, dest_path=dst, basepath=basepath)

        elif not os.path.isfile(src):
            dst = os.path.join(dest_path, item)
            generate_pages_recursive(from_path=src, template_path=template_path, dest_path=dst, basepath=basepath)