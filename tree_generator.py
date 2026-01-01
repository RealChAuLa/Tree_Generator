#!/usr/bin/env python3
"""
Directory Tree Generator
Generates a visual tree structure of files and folders in a directory.
"""

import os
import sys
from pathlib import Path


def generate_tree(directory, prefix="", ignore_patterns=None, max_depth=None, current_depth=0, script_name=None):
    """
    Generate a tree structure for a directory.

    Args:
        directory: Path to the directory to scan
        prefix: Prefix string for current level (used for recursion)
        ignore_patterns: Set of patterns to ignore (e.g., {'.git', '__pycache__', 'node_modules'})
        max_depth: Maximum depth to traverse (None for unlimited)
        current_depth: Current depth level (used for recursion)
        script_name: Name of the script file to exclude from output

    Returns:
        List of strings representing the tree structure
    """
    if ignore_patterns is None:
        ignore_patterns = {'.git', '__pycache__', '.pytest_cache', 'node_modules',
                           '.venv', 'venv', '__MACOSX', '.DS_Store', '*.pyc'}

    if max_depth is not None and current_depth >= max_depth:
        return []

    directory = Path(directory)
    lines = []

    try:
        # Get all items in directory and sort them (directories first, then files)
        items = sorted(directory.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))

        # Filter out ignored patterns and the script itself
        items = [item for item in items if not any(
            pattern.strip('*') in item.name if '*' in pattern else item.name == pattern
            for pattern in ignore_patterns
        ) and (script_name is None or item.name != script_name)]

        for i, item in enumerate(items):
            is_last = i == len(items) - 1

            # Determine the connector characters
            connector = "└── " if is_last else "├── "
            extension = "    " if is_last else "│   "

            # Add directory indicator for folders
            item_name = f"{item.name}/" if item.is_dir() else item.name

            # Add the current item to the tree
            lines.append(f"{prefix}{connector}{item_name}")

            # Recursively process subdirectories
            if item.is_dir():
                sub_lines = generate_tree(
                    item,
                    prefix + extension,
                    ignore_patterns,
                    max_depth,
                    current_depth + 1,
                    script_name
                )
                lines.extend(sub_lines)

    except PermissionError:
        lines.append(f"{prefix}[Permission Denied]")

    return lines


def main():
    """Main function to run the tree generator."""
    import argparse

    parser = argparse.ArgumentParser(
        description='Generate a visual tree structure of a directory',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                          # Current directory
  %(prog)s /path/to/dir             # Specific directory
  %(prog)s -d 2                     # Limit depth to 2 levels
  %(prog)s -o output.txt            # Save to file
  %(prog)s -i ".git" -i "*.pyc"     # Ignore specific patterns
        """
    )

    parser.add_argument(
        'directory',
        nargs='?',
        default='.',
        help='Directory to generate tree for (default: current directory)'
    )

    parser.add_argument(
        '-d', '--max-depth',
        type=int,
        help='Maximum depth to traverse'
    )

    parser.add_argument(
        '-o', '--output',
        help='Output file (default: print to stdout)'
    )

    parser.add_argument(
        '-i', '--ignore',
        action='append',
        help='Patterns to ignore (can be used multiple times)'
    )

    parser.add_argument(
        '--no-default-ignore',
        action='store_true',
        help='Do not use default ignore patterns'
    )

    args = parser.parse_args()

    # Setup ignore patterns
    ignore_patterns = set()
    if not args.no_default_ignore:
        ignore_patterns = {'.git', '__pycache__', '.pytest_cache', 'node_modules',
                           '.venv', 'venv', '__MACOSX', '.DS_Store', '*.pyc'}

    if args.ignore:
        ignore_patterns.update(args.ignore)

    # Get the directory path
    directory = Path(args.directory).resolve()

    if not directory.exists():
        print(f"Error: Directory '{directory}' does not exist", file=sys.stderr)
        sys.exit(1)

    if not directory.is_dir():
        print(f"Error: '{directory}' is not a directory", file=sys.stderr)
        sys.exit(1)

    # Generate the tree
    tree_lines = [f"{directory.name}/"]

    # Get the script name to exclude it from the output
    script_name = Path(__file__).name

    tree_lines.extend(generate_tree(directory, "", ignore_patterns, args.max_depth, script_name=script_name))

    # Output the result
    output_text = "\n".join(tree_lines)

    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(output_text)
        print(f"Tree structure saved to {args.output}")
    else:
        print(output_text)


if __name__ == "__main__":
    main()