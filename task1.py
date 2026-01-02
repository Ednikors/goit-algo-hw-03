import sys
from pathlib import Path
from shutil import copy2

# directories configuration
SOURCE_DIR = "source"
DESTINATION_DIR = "dist"

def copy_recursive(src, dst):
    """
    Recursively copies files from source to destination, sorting by extension.

    Parameters:
        src(Path): Source directory path
        dst(Path): Destination directory path

    Returns:
        int: Number of successfully copied files
    """
    count = 0
    
    try:
        for item in src.iterdir():
            try:
                # if item is directory - recursive call
                if item.is_dir():
                    count += copy_recursive(item, dst)
                    continue
                
                # if item is file - copy to appropriate subdirectory
                if item.is_file():
                    # get extension without dot, or 'no_extension' if none
                    extension = item.suffix[1:] if item.suffix else 'no_extension'
                    
                    # create target directory based on extension
                    target_dir = dst / extension
                    target_dir.mkdir(parents=True, exist_ok=True)
                    
                    # handle duplicate filenames
                    target_file = target_dir / item.name
                    counter = 1
                    while target_file.exists():
                        target_file = target_dir / f"{item.stem}_{counter}{item.suffix}"
                        counter += 1
                    
                    # copy file
                    copy2(item, target_file)
                    print(f"Copied: {item.name} -> {extension}/")
                    count += 1
                    
            except PermissionError as e:
                print(f"Permission denied: {item} ({e})", file=sys.stderr)
            except OSError as e:
                print(f"Error processing {item}: {e}", file=sys.stderr)
                
    except PermissionError as e:
        print(f"Cannot access directory: {src} ({e})", file=sys.stderr)
    
    return count


def main():
    """
    Main function that runs the file sorting program.
    """
    src = Path(SOURCE_DIR).resolve()
    dst = Path(DESTINATION_DIR).resolve()
    
    print("=" * 50)
    print("Recursive File Sorter by Extension")
    print("=" * 50)
    
    # validation: source must be a directory
    if not src.is_dir():
        print(f"Error: '{src}' is not a directory", file=sys.stderr)
        sys.exit(1)
    
    # validation: source and destination cannot be the same
    if src == dst:
        print("Error: source and destination cannot be the same", file=sys.stderr)
        sys.exit(1)
    
    # validation: destination cannot be inside source
    try:
        dst.relative_to(src)
        print("Error: destination cannot be inside source", file=sys.stderr)
        sys.exit(1)
    except ValueError:
        pass
    
    print(f"Source: {src}")
    print(f"Destination: {dst}")
    print("-" * 50)
    
    # create destination directory
    dst.mkdir(parents=True, exist_ok=True)
    
    # copy files recursively
    total_copied = copy_recursive(src, dst)
    
    print("-" * 50)
    print(f"Done! Copied {total_copied} file(s) to '{dst}'")
    print("=" * 50)


if __name__ == "__main__":
    main()