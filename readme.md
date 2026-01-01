# Directory Tree Generator

A Python script to visualize file and folder structures in a tree format.

## Usage

### Basic Usage
```bash
# Show tree of current directory
python tree_generator.py

# Show tree of specific directory
python tree_generator.py /path/to/directory

# Show tree with limited depth
python tree_generator.py -d 2

# Save output to file
python tree_generator.py -o tree_output.txt

# Ignore specific patterns
python tree_generator.py -i "*.log" -i "temp"

# Don't use default ignore patterns
python tree_generator.py --no-default-ignore
```

## Features

- **Visual Tree Structure**: Uses box-drawing characters (├──, └──, │) for clean visualization
- **Smart Sorting**: Directories appear before files, both sorted alphabetically
- **Auto-Exclusion**: Automatically excludes the script itself from the output
- **Default Ignore Patterns**: Automatically ignores common directories like `.git`, `__pycache__`, `node_modules`, etc.
- **Depth Control**: Limit how deep the tree traverses with `-d` option
- **Custom Ignore Patterns**: Add your own patterns to ignore with `-i` option
- **File Output**: Save the tree structure to a file with `-o` option

## Default Ignored Patterns

- `.git`
- `__pycache__`
- `.pytest_cache`
- `node_modules`
- `.venv`, `venv`
- `__MACOSX`
- `.DS_Store`
- `*.pyc`

## Examples

### Example 1: Current directory with depth limit
```bash
python tree_generator.py -d 3
```

### Example 2: Specific directory, save to file
```bash
python tree_generator.py ~/projects/myapp -o project_structure.txt
```

### Example 3: Custom ignore patterns
```bash
python tree_generator.py -i "*.tmp" -i "build" -i "dist"
```

### Example 4: Show everything (no default ignores)
```bash
python tree_generator.py --no-default-ignore
```

## Output Format

```
my-project/
├── config/
│   ├── settings.py
│   └── database.yml
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── product.py
│   │
│   └── utils/
│       ├── __init__.py
│       ├── helpers.py
│       └── validators.py
│
├── tests/
│   ├── __init__.py
│   ├── test_models.py
│   └── test_utils.py
│
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)