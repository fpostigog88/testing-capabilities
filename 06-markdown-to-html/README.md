# 06 - Markdown to HTML

A lightweight Markdown to HTML converter using pure Python.

## Features

- Headers (H1–H6)
- Bold and italic text
- Inline code and code blocks
- Links and images
- Unordered lists
- Paragraphs
- Full HTML document output

## Usage

```bash
cd 06-markdown-to-html

# Convert markdown to HTML (stdout)
python md2html.py input.md

# Convert to HTML file
python md2html.py input.md -o output.html
```

## Example

**Input (`input.md`):**
```markdown
# Hello World

This is **bold** and *italic* text.

- Item 1
- Item 2

[Visit Google](https://google.com)
```

**Output (`output.html`):**
```html
<!DOCTYPE html>
<html>
<body>
<h1>Hello World</h1>
<p>This is <strong>bold</strong> and <em>italic</em> text.</p>
<ul>
<li>Item 1</li>
<li>Item 2</li>
</ul>
<p><a href="https://google.com">Visit Google</a></p>
</body>
</html>
```

## Project Structure

```
06-markdown-to-html/
├── md2html.py    # Converter script
└── README.md     # Documentation
```

## Requirements

- Python 3.8+
- No external dependencies

## Supported Markdown Syntax

| Markdown | HTML |
|----------|------|
| `# Heading` | `<h1>Heading</h1>` |
| `## Subheading` | `<h2>Subheading</h2>` |
| `**bold**` | `<strong>bold</strong>` |
| `*italic*` | `<em>italic</em>` |
| `` `code` `` | `<code>code</code>` |
| `[text](url)` | `<a href="url">text</a>` |
| `![alt](url)` | `<img src="url" alt="alt" />` |
| `- item` | `<ul><li>item</li></ul>` |

## CLI Options

| Flag | Description |
|------|-------------|
| `input` | Markdown file path |
| `-o, --output` | Output HTML file path |
