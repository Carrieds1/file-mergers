# File Merger (Recursive)

A simple Python CLI tool to recursively find and merge files in a folder into a single file.

## Requirements

- Python 3.11+
- `pypdf`
- `python-docx`
- `docxcompose`

Install dependency:

```sh
pip install pypdf python-docx docxcompose

```

## Notes

If file order matters, prefix filenames:

```
01_intro.pdf
02_notes.pdf
```

## Usage

If no folder path is given, the current directory will be used.

```bash
python pdf_merge.py "FOLDER_PATH"
python docx_merge.py "FOLDER_PATH"
python txt_merge.py "FOLDER_PATH"
```
