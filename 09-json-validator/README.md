# 09 - JSON Validator

A CLI tool for validating, formatting, and analyzing JSON files.

## Features

- JSON validation with detailed error messages
- Pretty-print formatting with configurable indentation
- Key sorting alphabetically
- JSON statistics (depth, key count, nested objects)
- Key search in nested structures
- Output to file or stdout

## Usage

```bash
cd 09-json-validator

# Validate a JSON file
python json_validator.py data.json

# Format and pretty-print
python json_validator.py data.json --format

# Format with sorted keys and save to file
python json_validator.py data.json --format --sort -o formatted.json

# Show statistics
python json_validator.py data.json --stats

# Find all paths to a key named "name"
python json_validator.py data.json --find name
```

## Project Structure

```
09-json-validator/
├── json_validator.py  # Main script
└── README.md          # Documentation
```

## Requirements

- Python 3.8+
- No external dependencies

## CLI Options

| Flag | Description |
|------|-------------|
| `file` | JSON file path |
| `--format, -f` | Pretty-print formatted JSON |
| `--sort, -s` | Sort keys alphabetically |
| `--indent, -i` | Indentation spaces (default: 2) |
| `--stats` | Show JSON structure statistics |
| `--find` | Find all paths to a specific key |
| `--output, -o` | Save output to file |
