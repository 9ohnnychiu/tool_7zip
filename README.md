# extract.py — 7z Archive Extractor

A simple CLI tool to extract `.7z` archives using Python and [py7zr](https://github.com/miurahr/py7zr).

---

## Prerequisites

- **[uv](https://docs.astral.sh/uv/)** installed on your system
- A virtual environment with `py7zr` installed (see [Setup](#setup))

---

## Setup

If the virtual environment (`.venv`) does not exist yet, run:

```bash
uv venv .venv
uv pip install py7zr --python .venv\Scripts\python.exe
```

---

## Usage

There are two ways to run the tool:

### Option 1: Run directly with `uv run`

No need to activate anything — `uv run` handles the virtual environment automatically.

```bash
# Extract a single archive
uv run extract.py myfile.7z

# Extract to a specific directory
uv run extract.py myfile.7z --output ./extracted

# List contents without extracting
uv run extract.py myfile.7z --list

# Extract a password-protected archive
uv run extract.py myfile.7z --password secret

# Extract all .7z files in the current directory
uv run extract.py *.7z
```

### Option 2: Activate the virtual environment first

Activate the UV-managed Python shell, then run `extract.py` with `python` directly.

**Step 1 — Activate the virtual environment:**

```bash
# Windows (cmd)
.venv\Scripts\activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

**Step 2 — Run the tool:**

```bash
# Extract a single archive
python extract.py myfile.7z

# Extract to a specific directory
python extract.py myfile.7z --output ./extracted

# List contents without extracting
python extract.py myfile.7z --list

# Extract a password-protected archive
python extract.py myfile.7z --password secret

# Extract all .7z files in the current directory
python extract.py *.7z
```

**Step 3 — Deactivate when done (optional):**

```bash
deactivate
```

---

## Command Reference

| Flag | Description |
|---|---|
| `archives` | One or more `.7z` files (glob patterns like `*.7z` supported) |
| `-o`, `--output` | Output directory (default: folder named after the archive) |
| `-l`, `--list` | List archive contents without extracting |
| `-p`, `--password` | Password for encrypted archives |

---

## Examples

```bash
# List what's inside an archive
uv run extract.py backup.7z --list

# Extract to current directory structure
uv run extract.py project.7z

# Extract multiple archives to a shared folder
uv run extract.py file1.7z file2.7z --output ./all_extracted

# Handle a password-protected archive
uv run extract.py secrets.7z --password mypassword
```
