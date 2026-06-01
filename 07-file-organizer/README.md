# 07 - File Organizer

A CLI tool that organizes files by sorting them into folders based on their extensions.

## Features

- Automatic categorization (Images, Documents, Audio, Video, Code, etc.)
- Dry-run mode to preview changes
- Duplicate file handling (renames with counter)
- Supports 40+ file extensions

## Usage

```bash
cd 07-file-organizer

# Preview changes (dry run)
python organizer.py ~/Downloads --dry-run

# Actually organize files
python organizer.py ~/Downloads

# Organize a specific folder
python organizer.py "C:\Users\cadel\Downloads"
```

## Default Categories

| Category | Extensions |
|----------|------------|
| Images | .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp, .ico |
| Documents | .pdf, .doc, .docx, .txt, .rtf, .odt, .md |
| Spreadsheets | .xls, .xlsx, .csv, .ods |
| Presentations | .ppt, .pptx, .odp |
| Audio | .mp3, .wav, .flac, .aac, .ogg, .m4a, .wma |
| Video | .mp4, .avi, .mkv, .mov, .wmv, .flv, .webm |
| Archives | .zip, .rar, .7z, .tar, .gz, .bz2 |
| Code | .py, .js, .html, .css, .java, .cpp, .c, .h, .go, .rs, .rb, .php |
| Executables | .exe, .msi, .dmg, .pkg, .deb, .rpm, .appimage |
| Other | Any unlisted extension |

## Project Structure

```
07-file-organizer/
├── organizer.py    # Main script
└── README.md       # Documentation
```

## Requirements

- Python 3.8+
- No external dependencies

## CLI Options

| Flag | Description |
|------|-------------|
| `directory` | Target directory to organize |
| `--dry-run, -n` | Preview changes without moving files |
