from copy_static import copy_static
from generate_page import generate_page, generate_pages_recursive

import shutil, sys

def main() -> None:
    static = "./static"
    public = "./docs"

    print("Deleting the docs directory...")
    shutil.rmtree(public, ignore_errors=True) # setting ignore_errors to True allows us to bypass the error when the public directory doessnt exist

    print("Copying static files to the docs directory...")
    copy_static(static, public) # copying files from the static directory (source) to the public directory (destination)

    basepath = sys.argv[1]

    generate_pages_recursive(from_path="./content", template_path="template.html", dest_path="./docs", basepath = basepath)

if __name__ == "__main__":
    main()