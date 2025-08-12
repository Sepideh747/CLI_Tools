import os
import argparse

def rename_files(folder, prefix):
    try:
        files = os.listdir(folder)
        for index, filename in enumerate(files):
            ext = os.path.splitext(filename)[1]
            new_name = f"{prefix}_{index + 1}{ext}"
            os.rename(os.path.join(folder, filename), os.path.join(folder, new_name))
        print("Files renamed successfully.")
    except Exception as e:
            print(f"Error: {e}")
        
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Rename all files in a folder with a give prefix.")
    parser.add_argument("folder", help="Folder containing the files")
    parser.add_argument("prefix", help="Prefix for renamed files")
    args = parser.parse_args()

    rename_files(args.folder, args.prefix)