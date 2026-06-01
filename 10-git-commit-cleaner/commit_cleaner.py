#!/usr/bin/env python3
"""Git Commit Cleaner - Interactive commit message editor for recent commits."""

import subprocess
import sys
import re
from typing import List, Optional


COMMIT_TYPES = [
    "feat", "fix", "docs", "style", "refactor", "test", "chore", "build", "ci", "perf"
]


def run_git(args: List[str]) -> tuple[bool, str]:
    """Run a git command and return (success, output)."""
    try:
        result = subprocess.run(
            ["git"] + args,
            capture_output=True,
            text=True,
            check=True
        )
        return True, result.stdout.strip()
    except subprocess.CalledProcessError as e:
        return False, e.stderr.strip()
    except FileNotFoundError:
        return False, "git command not found"


def get_recent_commits(count: int = 5) -> List[dict]:
    """Get recent commits with hash, subject, and body."""
    success, output = run_git([
        "log", f"-{count}",
        "--format=%H|%s|%b|---END---",
        "--reverse"
    ])
    
    if not success:
        print(f"Error: {output}")
        return []
    
    commits = []
    raw_commits = output.split("---END---")
    
    for raw in raw_commits:
        raw = raw.strip()
        if not raw:
            continue
        parts = raw.split("|", 2)
        if len(parts) >= 2:
            commits.append({
                "hash": parts[0][:7],
                "full_hash": parts[0],
                "subject": parts[1],
                "body": parts[2] if len(parts) > 2 else ""
            })
    
    return commits


def validate_commit_message(subject: str) -> tuple[bool, str]:
    """Validate a commit message against conventional commits format."""
    if len(subject) > 72:
        return False, "Subject exceeds 72 characters"
    
    if len(subject) < 10:
        return False, "Subject is too short (min 10 chars)"
    
    pattern = r"^(feat|fix|docs|style|refactor|test|chore|build|ci|perf)(\(.+\))?: .+"
    if not re.match(pattern, subject):
        return False, f"Subject should follow conventional commits (e.g., 'feat: add login')"
    
    return True, "Valid"


def format_suggestion(subject: str) -> str:
    """Suggest a formatted commit message."""
    # Lowercase and clean up
    clean = subject.strip().lower()
    
    # Try to detect type
    suggested_type = "feat"
    for t in COMMIT_TYPES:
        if clean.startswith(t) or t in clean.split()[0]:
            suggested_type = t
            break
    
    # Remove type if already in message
    for t in COMMIT_TYPES:
        if clean.startswith(f"{t}: ") or clean.startswith(f"{t}:"):
            clean = clean[len(t)+1:].strip()
            suggested_type = t
            break
    
    # Capitalize first letter after type
    if clean:
        clean = clean[0].upper() + clean[1:]
    
    return f"{suggested_type}: {clean}"


def rewrite_commit(commit_hash: str, new_message: str) -> bool:
    """Rewrite a commit message using git commit --amend or rebase."""
    # For the most recent commit, use amend
    success, _ = run_git(["commit", "--amend", "-m", new_message])
    return success


def interactive_mode():
    """Interactive mode to review and clean recent commits."""
    print("Git Commit Cleaner - Interactive Mode")
    print("=" * 50)
    
    # Check if in git repo
    success, _ = run_git(["rev-parse", "--git-dir"])
    if not success:
        print("Error: Not in a git repository")
        sys.exit(1)
    
    commits = get_recent_commits(5)
    if not commits:
        print("No commits found")
        return
    
    print(f"\nFound {len(commits)} recent commits:\n")
    
    for i, commit in enumerate(commits, 1):
        print(f"[{i}] {commit['hash']} - {commit['subject']}")
        valid, msg = validate_commit_message(commit['subject'])
        status = "Valid" if valid else f"Invalid: {msg}"
        print(f"    Status: {status}")
        
        if not valid:
            suggestion = format_suggestion(commit['subject'])
            print(f"    Suggestion: {suggestion}")
        print()
    
    print("\nNote: To rewrite older commits, use:")
    print("  git rebase -i HEAD~N")
    print("  git commit --amend -m \"new message\"")
    print("  git rebase --continue")


def main():
    """CLI entry point."""
    import argparse
    parser = argparse.ArgumentParser(description="Git Commit Cleaner")
    parser.add_argument("--interactive", "-i", action="store_true", help="Interactive review mode")
    parser.add_argument("--validate", help="Validate a commit message")
    parser.add_argument("--format", help="Format a commit message")
    
    args = parser.parse_args()
    
    if args.validate:
        valid, msg = validate_commit_message(args.validate)
        print(f"Validation: {msg}")
        sys.exit(0 if valid else 1)
    
    if args.format:
        suggestion = format_suggestion(args.format)
        print(f"Suggestion: {suggestion}")
        sys.exit(0)
    
    if args.interactive or len(sys.argv) == 1:
        interactive_mode()


if __name__ == "__main__":
    main()
