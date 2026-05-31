# Natural Language File Renamer (`nlrename`)

A CLI tool to rename files using **natural language transformations** (regex, dates, case, sequential numbering).

## Features
- **Regex substitution**: `s/foo/bar/`
- **Date transformations**: `today`, `yesterday`, `YYYY-MM-DD`, `1 week ago`
- **Case transformations**: `upper`, `lower`, `title`
- **Sequential numbering**: `seq:start:step`
- **Dry run mode**: Preview changes before applying

## Installation
```bash
pip install click python-dateutil
chmod +x nlrename.py
```

## Usage
```bash
# Rename files using regex and dates
./nlrename.py "s/foo/bar/" "today + {original}" --files file1.txt file2.txt

# Preview changes (dry run)
./nlrename.py "upper" --files file1.txt --dry-run

# Sequential numbering
./nlrename.py "seq:1:1" --files file1.txt file2.txt
```

## Examples
| Transformation          | Input File       | Output File               |
|------------------------|------------------|---------------------------|
| `s/foo/bar/`           | `test_foo.txt`   | `test_bar.txt`            |
| `today + {original}`   | `notes.txt`      | `2026-05-31 + notes.txt`  |
| `upper`                | `readme.txt`     | `README.TXT`              |
| `seq:1:1`              | `file1.txt`      | `file01.txt`              |

## Note
This repository was published under `fairyfemirins/natural-language-file-renamer-1780254990` due to namespace restrictions in cron mode. See [TRANSFER.md](TRANSFER.md) for transfer instructions.

## License
MIT