#!/usr/bin/env python3

"""
Recursive Word Document Merger CLI Tool

Merges all .docx files in a given directory (and subdirectories)
into a single output file called 'merged_docs.docx'.

Usage:
    python docx_merge.py "FOLDER_PATH"

If no folder path is provided, the current working directory is used.
"""

import sys
from pathlib import Path
from docx import Document
from docxcompose.composer import Composer


def collect_docs(folder):
    """
    Recursively collect all .docx files.

    Args:
        folder (Path): Root directory

    Returns:
        list of Path objects (sorted)
    """
    doc_files = []

    for path in folder.rglob("*.docx"):
        if path.name != "merged_docs.docx":
            doc_files.append(path)

    doc_files.sort()
    return doc_files


def merge_docs(doc_list, output):
    """
    Merge Word documents into one file.

    Args:
        doc_list (list[Path]): Input documents
        output (Path): Output file path
    """
    total = len(doc_list)

    base_doc = Document(str(doc_list[0]))
    composer = Composer(base_doc)

    print(f"[1/{total}] Adding: {doc_list[0].name}")

    for i in range(1, total):
        doc_path = doc_list[i]

        try:
            print(f"[{i+1}/{total}] Adding: {doc_path.name}")
            doc = Document(str(doc_path))
            composer.append(doc)

        except Exception as e:
            print(f"Skipping {doc_path.name}: {e}")

    composer.save(str(output))

    print("\nMerge complete")
    print(f"Saved to: {output}")


def main():
    """
    Entry point for CLI execution.
    """
    print("Starting Word merge...\n")

    if len(sys.argv) > 1:
        root_folder = Path(sys.argv[1])
    else:
        root_folder = Path.cwd()

    if not root_folder.exists():
        print("Folder does not exist.")
        sys.exit(1)

    output_file = root_folder / "merged_docs.docx"

    docs = collect_docs(root_folder)

    if not docs:
        print("No .docx files found.")
        return

    print(f"Found {len(docs)} documents\n")

    merge_docs(docs, output_file)


if __name__ == "__main__":
    main()