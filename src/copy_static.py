import os, shutil

def copy_static(src: str, dst: str) -> None:
    if not os.path.exists(dst): # if the destination does not yet exist, create the destination
        os.mkdir(dst) # will always be a directory as 1. its at the top level of the function 2. files are immediately copied

    for item in os.listdir(src):
        from_path = os.path.join(src, item)
        dest_path = os.path.join(dst, item)
        print(f"* {from_path} - > {dest_path}")

        if os.path.isfile(from_path):
            shutil.copy(from_path, dest_path)
        else:
            copy_static(from_path, dest_path)