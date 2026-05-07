#!/usr/bin/env python3

"""
Recursive PDF Merger CLI Tool

Merges all PDF files in a given directory (and subdirectories)
into a single output file called 'merged_pdfs.pdf'.

Usage:
    python pdf_merge.py "FOLDER_PATH"

If no folder path is provided, the current working directory is used.
"""

import sys
import os
from pathlib import Path
from pypdf import PdfWriter, PdfReader


def collect_pdfs(folder):
    """
    Recursively collect all PDF files from a folder.

    Args:
        folder (Path): Root directory to search.

    Returns:
        list[Path]: Sorted list of PDF file paths.

    Notes:
        - Searches all subdirectories.
        - Skips 'merged_pdfs.pdf' to prevent self-merging.
    """
    pdf_files = []

    for path in folder.rglob("*.pdf"):
        if path.name != "merged_pdfs.pdf":
            pdf_files.append(path)

    pdf_files.sort()
    return pdf_files


def merge_pdfs(pdf_list, output):
    """
    Merge a list of PDFs into a single output file.

    Args:
        pdf_list (list[Path]): List of PDF files to merge.
        output (Path): Output file path.

    Behavior:
        - Displays progress (e.g. [3/20])
        - Shows only filenames (not full paths)
        - Suppresses internal pypdf warnings
        - Skips problematic files safely
    """
    writer = PdfWriter()
    total = len(pdf_list)

    original_stderr = sys.stderr
    sys.stderr = open(os.devnull, "w")

    try:
        for index in range(total):
            pdf = pdf_list[index]

            try:
                print(f"[{index + 1}/{total}] Adding: {pdf.name}")

                reader = PdfReader(str(pdf))

                for page in reader.pages:
                    writer.add_page(page)

            except Exception as e:
                print(f"Skipping {pdf.name}: {e}")

    finally:
        sys.stderr.close()
        sys.stderr = original_stderr

    with open(output, "wb") as f:
        writer.write(f)

    print("\nMerge complete")
    print(f"Saved to: {output}")


def main():
    """
    Main entry point for CLI execution.

    Behavior:
        - Accepts an optional folder path argument
        - Defaults to current directory if none provided
        - Validates folder exists
        - Collects and merges PDFs
    """
    print("Starting PDF merge...\n")

    if len(sys.argv) > 1:
        root_folder = Path(sys.argv[1])
    else:
        root_folder = Path.cwd()

    if not root_folder.exists():
        print("Folder does not exist.")
        sys.exit(1)

    output_file = root_folder / "merged_pdfs.pdf"

    pdfs = collect_pdfs(root_folder)

    if not pdfs:
        print("No PDFs found.")
        return

    print(f"Found {len(pdfs)} PDFs\n")

    merge_pdfs(pdfs, output_file)


if __name__ == "__main__":
    main()