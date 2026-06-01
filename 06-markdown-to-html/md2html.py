#!/usr/bin/env python3
"""Markdown to HTML Converter — Simple markdown parser."""

import re
import sys
import argparse
from typing import List


def parse_headers(text: str) -> str:
    """Convert markdown headers (# ## ###) to HTML <h1> <h2> <h3>."""
    for level in range(6, 0, -1):
        pattern = re.compile(rf"^{{'#' * {level}}} \s*(.+)$", re.MULTILINE)
        text = pattern.sub(rf"<h{level}>\1</h{level}>", text)
    return text


def parse_bold(text: str) -> str:
    """Convert **text** to <strong>text</strong>."""
    return re.sub(r"\*\*(.+?)\*\*", r"<strong></strong>", text)


def parse_italic(text: str) -> str:
    """Convert *text* to <em>text</em>."""
    return re.sub(r"(?<!\*)\*(?!\*)(.+?)\*(?!\*)", r"<em></em>", text)


def parse_code_inline(text: str) -> str:
    """Convert `code` to <code>code</code>."""
    return re.sub(r"`([^`]+)`", r"<code></code>", text)


def parse_links(text: str) -> str:
    """Convert [text](url) to <a href="url">text</a>."""
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href=""></a>', text)


def parse_images(text: str) -> str:
    """Convert ![alt](url) to <img src="url" alt="alt" />."""
    return re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img src="" alt="" />', text)


def parse_code_blocks(text: str) -> str:
    """Convert ```code``` blocks to <pre><code>."""
    pattern = re.compile(r"```(\w+)?
(.*?)```", re.DOTALL)
    return pattern.sub(r'<pre><code></code></pre>', text)


def parse_lists(text: str) -> str:
    """Convert markdown lists to HTML <ul>/<li>."""
    lines = text.split('
')
    result = []
    in_list = False
    
    for line in lines:
        if line.startswith('- ') or line.startswith('* '):
            if not in_list:
                result.append('<ul>')
                in_list = True
            content = line[2:]
            result.append(f'<li>{content}</li>')
        else:
            if in_list:
                result.append('</ul>')
                in_list = False
            result.append(line)
    
    if in_list:
        result.append('</ul>')
    
    return '
'.join(result)


def parse_paragraphs(text: str) -> str:
    """Wrap non-tag lines in <p> tags."""
    lines = text.split('
')
    result = []
    
    for line in lines:
        stripped = line.strip()
        if not stripped:
            result.append('')
            continue
        if stripped.startswith('<') and not stripped.startswith('<code>'):
            result.append(line)
        else:
            result.append(f'<p>{stripped}</p>')
    
    return '
'.join(result)


def markdown_to_html(markdown: str) -> str:
    """Convert markdown text to HTML.
    
    Args:
        markdown: Raw markdown text
    
    Returns:
        HTML string
    """
    html = markdown
    html = parse_code_blocks(html)
    html = parse_images(html)
    html = parse_links(html)
    html = parse_headers(html)
    html = parse_bold(html)
    html = parse_italic(html)
    html = parse_code_inline(html)
    html = parse_lists(html)
    html = parse_paragraphs(html)
    
    return f"<!DOCTYPE html>
<html>
<body>
{html}
</body>
</html>"


def main() -> None:
    """CLI entry point for markdown conversion."""
    parser = argparse.ArgumentParser(description="Convert Markdown to HTML")
    parser.add_argument("input", help="Input markdown file")
    parser.add_argument("-o", "--output", help="Output HTML file (default: stdout)")
    
    args = parser.parse_args()
    
    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            markdown = f.read()
    except FileNotFoundError:
        print(f"Error: File '{args.input}' not found", file=sys.stderr)
        sys.exit(1)
    
    html = markdown_to_html(markdown)
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f"Converted to {args.output}")
    else:
        print(html)


if __name__ == "__main__":
    main()
