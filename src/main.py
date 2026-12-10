from copy_static import copy_static
from generate_page import generate_page

import os, shutil

def main() -> None:
    static = "./static"
    public = "./public"

    print("Deleting public directory...")
    shutil.rmtree(public, ignore_errors=True) # setting ignore_errors to True allows us to bypass the error when the public directory doessnt exist

    print("Copying static files to public directory...")
    copy_static(static, public) # copying files from the static directory (source) to the public directory (destination)

    generate_page(from_path="./content/index.md", template_path="template.html", dest_path="./public/index.html")

if __name__ == "__main__":
    main()