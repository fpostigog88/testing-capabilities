#!/usr/bin/env python3
"""File Organizer - Sorts files by extension into folders."""

import os
import shutil
import argparse
from pathlib import Path
from typing import Dict, Set


# Default file type categories
DEFAULT_CATEGORIES: Dict[str, str] = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".md"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods"},
    "Presentations": {".ppt", ".pptx", ".odp"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a", ".wma"},
    "Video": {".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"},
    "Code": {".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".h", ".go", ".rs", ".rb", ".php"},
    "Executables": {".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm", ".appimage"},
}


def get_category(extension: str) -> str:
    """Determine the category for a file extension."""
    ext_lower = extension.lower()
    for category, extensions in DEFAULT_CATEGORIES.items():
        if ext_lower in extensions:
            return category
    return "Other"


def organize_files(source_dir: str, dry_run: bool = False) -> Dict[str, int]:
    """Organize files in a directory by extension."""
    source = Path(source_dir)
    if not source.exists():
        raise FileNotFoundError(f"Directory not found: {source_dir}")
    
    stats: Dict[str, int] = {}
    
    for item in source.iterdir():
        if item.is_file():
            ext = item.suffix
            category = get_category(ext)
            target_dir = source / category
            
            if dry_run:
                print(f"Would move: {item.name} -> {category}/")
            else:
                target_dir.mkdir(exist_ok=True)
                target_path = target_dir / item.name
                
                # Handle duplicate filenames
                if target_path.exists():
                    stem = target_path.stem
                    suffix = target_path.suffix
                    counter = 1
                    while target_path.exists():
                        target_path = target_dir / f"{stem}_{counter}{suffix}"
                        counter += 1
                
                shutil.move(str(item), str(target_path))
                print(f"Moved: {item.name} -> {category}/")
            
            stats[category] = stats.get(category, 0) + 1
    
    return stats


def main() -> None:
    """CLI entry point for file organization."""
    parser = argparse.ArgumentParser(description="Organize files by extension")
    parser.add_argument("directory", help="Directory to organize")
    parser.add_argument("--dry-run", "-n", action="store_true", help="Preview changes without moving")
    
    args = parser.parse_args()
    
    print(f"Organizing: {args.directory}")
    if args.dry_run:
        print("(DRY RUN - no files will be moved)")
    
    try:
        stats = organize_files(args.directory, dry_run=args.dry_run)
        
        print("\n" + "="*40)
        print("Summary:")
        for category, count in sorted(stats.items()):
            print(f"  {category}: {count} files")
        print(f"\nTotal files: {sum(stats.values())}")
        
    except Exception as e:
        print(f"Error: {e}")
        exit(1)


if __name__ == "__main__":
    main()
