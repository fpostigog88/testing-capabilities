#!/usr/bin/env python3
"""JSON Validator - Validates, formats, and analyzes JSON files."""

import json
import sys
import argparse
from pathlib import Path
from typing import Any, Dict, List


def validate_json(content: str) -> tuple[bool, str]:
    """Validate JSON string. Returns (is_valid, error_message)."""
    try:
        json.loads(content)
        return True, ""
    except json.JSONDecodeError as e:
        return False, f"Invalid JSON at line {e.lineno}, column {e.colno}: {e.msg}"


def format_json(data: Any, indent: int = 2, sort_keys: bool = False) -> str:
    """Format JSON with specified indentation and optional key sorting."""
    return json.dumps(data, indent=indent, sort_keys=sort_keys, ensure_ascii=False)


def get_stats(data: Any) -> Dict[str, Any]:
    """Analyze JSON structure and return statistics."""
    stats = {"type": type(data).__name__, "keys": 0, "values": 0, "nested": 0, "max_depth": 0}
    
    def analyze(obj, depth=0):
        stats["max_depth"] = max(stats["max_depth"], depth)
        if isinstance(obj, dict):
            stats["keys"] += len(obj)
            for v in obj.values():
                stats["values"] += 1
                if isinstance(v, (dict, list)):
                    stats["nested"] += 1
                    analyze(v, depth + 1)
        elif isinstance(obj, list):
            for item in obj:
                if isinstance(item, (dict, list)):
                    stats["nested"] += 1
                    analyze(item, depth + 1)
    
    analyze(data)
    return stats


def find_key(data: Any, target: str) -> List[str]:
    """Find all paths to a specific key in nested JSON."""
    paths = []
    
    def search(obj, path=""):
        if isinstance(obj, dict):
            for k, v in obj.items():
                current = f"{path}.{k}" if path else k
                if k == target:
                    paths.append(current)
                if isinstance(v, (dict, list)):
                    search(v, current)
        elif isinstance(obj, list):
            for i, item in enumerate(obj):
                current = f"{path}[{i}]"
                if isinstance(item, (dict, list)):
                    search(item, current)
    
    search(data)
    return paths


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="JSON Validator and Formatter")
    parser.add_argument("file", help="JSON file to process")
    parser.add_argument("--format", "-f", action="store_true", help="Format and output pretty JSON")
    parser.add_argument("--sort", "-s", action="store_true", help="Sort keys alphabetically")
    parser.add_argument("--indent", "-i", type=int, default=2, help="Indentation spaces")
    parser.add_argument("--stats", action="store_true", help="Show JSON statistics")
    parser.add_argument("--find", help="Find all paths to a specific key")
    parser.add_argument("--output", "-o", help="Output file (default: stdout)")
    
    args = parser.parse_args()
    
    try:
        content = Path(args.file).read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"Error: File '{args.file}' not found", file=sys.stderr)
        sys.exit(1)
    
    is_valid, error = validate_json(content)
    if not is_valid:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
    
    print(f"Valid JSON: {args.file}")
    data = json.loads(content)
    
    if args.stats:
        stats = get_stats(data)
        print("\nStatistics:")
        for key, value in stats.items():
            print(f"  {key}: {value}")
    
    if args.find:
        paths = find_key(data, args.find)
        print(f"\nPaths to key '{args.find}':")
        for p in paths:
            print(f"  {p}")
    
    if args.format or args.output:
        formatted = format_json(data, indent=args.indent, sort_keys=args.sort)
        if args.output:
            Path(args.output).write_text(formatted, encoding="utf-8")
            print(f"\nFormatted JSON saved to: {args.output}")
        else:
            print("\nFormatted JSON:")
            print(formatted)


if __name__ == "__main__":
    main()
