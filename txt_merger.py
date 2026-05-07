#!/usr/bin/env python3

"""
Recursive Text Merger CLI Tool

Merges all text-based files (.txt, .log, .csv, etc.) in a directory
and its subdirectories into a single file called 'merged_text.txt'.

Usage:
    python text_merge.py "FOLDER_PATH" [extensions...]

Examples:
    python text_merge.py folder
    python text_merge.py folder txt log csv
"""

import sys
from pathlib import Path


DEFAULT_EXTENSIONS = [
    ".txt",
    ".log",
    ".csv",
    ".md",
    ".json",
    ".xml"
]


def collect_files(folder, extensions) :
    """
    Collect files recursively based on extensions.

    Args:
        folder (Path): Root directory
        extensions (list[str]): Allowed file extensions

    Returns:
        list[Path]: Sorted list of matching files
    """
    files = []

    for path in folder.rglob("*"):
        if path.is_file() and path.suffix.lower() in extensions:
            if path.name != "merged_text.txt":
                files.append(path)

    files.sort()
    return files


def merge_files(files, output):
    """
    Merge text files into a single file.

    Args:
        files (list[Path]): Files to merge
        output (Path): Output file path
    """
    total = len(files)

    with open(output, "w", encoding="utf-8") as outfile:
        for i in range(total):
            file = files[i]

            try:
                print(f"[{i+1}/{total}] Adding: {file.name}")

                with open(file, "r", encoding="utf-8", errors="ignore") as infile:
                    content = infile.read()

                outfile.write(f"\n--- {file.name} ---\n\n")
                outfile.write(content)

            except Exception as e:
                print(f"Skipping {file.name}: {e}")

    print("\nMerge complete")
    print(f"Saved to: {output}")


def main():
    """
    CLI entry point.
    """
    print("Starting text merge...\n")

    if len(sys.argv) > 1:
        root_folder = Path(sys.argv[1])
    else:
        root_folder = Path.cwd()

    if not root_folder.exists():
        print("Folder does not exist.")
        sys.exit(1)

    if len(sys.argv) > 2:
        extensions = []
        for ext in sys.argv[2:]:
            if not ext.startswith("."):
                ext = "." + ext
            extensions.append(ext.lower())
    else:
        extensions = DEFAULT_EXTENSIONS

    output_file = root_folder / "merged_text.txt"

    files = collect_files(root_folder, extensions)

    if not files:
        print("No matching files found.")
        return

    print(f"Found {len(files)} files")
    print(f"Extensions: {', '.join(extensions)}\n")

    merge_files(files, output_file)


if __name__ == "__main__":
    main()