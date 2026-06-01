# 10 - Git Commit Cleaner

A CLI tool for reviewing, validating, and formatting Git commit messages.

## Features

- Interactive review of recent commits
- Conventional commits validation
- Automatic message formatting suggestions
- Detects commit type (feat, fix, docs, etc.)
- Subject length validation (max 72 chars)

## Usage

```bash
cd 10-git-commit-cleaner

# Interactive review of recent commits
python commit_cleaner.py --interactive

# Validate a commit message
python commit_cleaner.py --validate "feat: add user authentication"

# Get formatted suggestion
python commit_cleaner.py --format "added login feature"
```

## Conventional Commits Format

```
<type>(<scope>): <subject>

<body>
```

**Types:** feat, fix, docs, style, refactor, test, chore, build, ci, perf

## Example Output

```
Git Commit Cleaner - Interactive Mode
==================================================

Found 3 recent commits:

[1] a1b2c3d - added login feature
    Status: Invalid: Subject should follow conventional commits
    Suggestion: feat: Added login feature

[2] e4f5g6h - FIX: broken logout
    Status: Invalid: Subject should follow conventional commits
    Suggestion: fix: Broken logout

[3] i7j8k9l - docs: update README
    Status: Valid
```

## Project Structure

```
10-git-commit-cleaner/
├── commit_cleaner.py  # Main script
└── README.md          # Documentation
```

## Requirements

- Python 3.8+
- Git installed and accessible in PATH
- No external Python dependencies

## CLI Options

| Flag | Description |
|------|-------------|
| `--interactive, -i` | Review recent commits interactively |
| `--validate` | Validate a commit message string |
| `--format` | Format a raw message into conventional commit |
