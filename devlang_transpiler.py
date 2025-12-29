#!/usr/bin/env python3
"""
DevLang Transpiler - A simple, intuitive programming language for all developers
Combines Python's simplicity with clear, readable syntax

Version: 1.0.0
Author: Siddharth
GitHub: https://github.com/siddharth-1118/devlang
"""

import sys
import os
from pathlib import Path

VERSION = "1.0.0"

# DevLang → Python keyword mappings
KEYWORD_MAP = {
    # Functions
    "func": "def",
    "function": "def",
    "return": "return",
    "give": "return",
    
    # Conditionals
    "when": "if",
    "otherwise": "else",
    "orelse": "elif",
    
    # Loops
    "loop": "for",
    "repeat": "while",
    "each": "for",
    
    # Loop Control
    "stop": "break",
    "skip": "continue",
    "pass": "pass",
    
    # Logic & Booleans
    "and": "and",
    "or": "or",
    "not": "not",
    "yes": "True",
    "no": "False",
    "true": "True",
    "false": "False",
    "null": "None",
    "nothing": "None",
    
    # Operators
    "in": "in",
    "is": "is",
    "as": "as",
    
    # Classes
    "class": "class",
    "type": "class",
    "this": "self",
    
    # Exceptions
    "try": "try",
    "catch": "except",
    "finally": "finally",
    "throw": "raise",
    
    # Imports
    "import": "import",
    "from": "from",
    "use": "import",
    
    # Memory
    "remove": "del",
    "delete": "del",
    
    # Advanced
    "assert": "assert",
    "check": "assert",
    "with": "with",
    "using": "with",
    "lambda": "lambda",
    "yield": "yield",
    "global": "global",
    "nonlocal": "nonlocal",
}

# Function-like keywords (with parentheses)
FUNCTION_KEYWORDS = {
    "show": "print",
    "display": "print",
    "output": "print",
    "ask": "input",
    "get": "input",
    "length": "len",
    "size": "len",
    "range": "range",
    "type": "type",
}

def translate_line(line: str) -> str:
    """Translate a single line from DevLang to Python."""
    stripped = line.lstrip()
    indent = line[: len(line) - len(stripped)]
    
    # Handle empty lines and comments
    if not stripped or stripped.startswith('#'):
        return line
    
    # Handle "from X import Y" pattern
    if stripped.startswith("from "):
        parts = stripped.split()
        if len(parts) >= 4 and parts[2] == "import":
            return line
    
    # Replace statement keywords (at start of line)
    for devlang_kw, python_kw in KEYWORD_MAP.items():
        if stripped.startswith(devlang_kw + " "):
            stripped = stripped.replace(devlang_kw, python_kw, 1)
            break
        elif stripped.startswith(devlang_kw + ":"):
            stripped = stripped.replace(devlang_kw, python_kw, 1)
            break
    
    # Replace inline boolean/logic words
    inline_keywords = [
        ("and", "and"),
        ("or", "or"),
        ("not", "not"),
        ("yes", "True"),
        ("no", "False"),
        ("true", "True"),
        ("false", "False"),
        ("null", "None"),
        ("nothing", "None"),
        ("in", "in"),
        ("is", "is"),
        ("as", "as"),
        ("this", "self"),
    ]
    
    for devlang_kw, python_kw in inline_keywords:
        stripped = stripped.replace(" " + devlang_kw + " ", " " + python_kw + " ")
        stripped = stripped.replace(" " + devlang_kw + "(", " " + python_kw + "(")
        stripped = stripped.replace(" " + devlang_kw + ")", " " + python_kw + ")")
    
    # Replace function-like keywords
    for devlang_fn, python_fn in FUNCTION_KEYWORDS.items():
        stripped = stripped.replace(devlang_fn + "(", python_fn + "(")
    
    return indent + stripped

def devlang_to_python(source_code: str) -> str:
    """Convert DevLang source code to Python."""
    lines = source_code.splitlines()
    translated_lines = [translate_line(line) for line in lines]
    return "\n".join(translated_lines)

def run_devlang_file(filepath: str):
    """Read, transpile, and execute a DevLang file."""
    src_path = Path(filepath)
    
    if not src_path.exists():
        print(f"Error: File '{filepath}' not found")
        print("")
        print("Usage: devlang <file.dev>")
        print("Try: devlang --help")
        sys.exit(1)
    
    # Read source code
    try:
        source_code = src_path.read_text(encoding="utf-8")
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)
    
    # Transpile to Python
    python_code = devlang_to_python(source_code)
    
    # Save generated Python (for debugging)
    output_path = src_path.with_suffix(".dev.py")
    try:
        output_path.write_text(python_code, encoding="utf-8")
    except Exception as e:
        print(f"Warning: Could not save generated Python file: {e}")
    
    # Execute
    try:
        exec(compile(python_code, str(output_path), "exec"), {})
    except Exception as e:
        print(f"Runtime Error: {e}")
        print(f"\nGenerated Python code saved to: {output_path}")
        sys.exit(1)

def show_help():
    """Display help message."""
    help_text = f"""DevLang Programming Language v{VERSION}
    
A simple, intuitive programming language for all developers.

Usage: devlang <file.dev>
       devlang [options]

Options:
  --help, -h      Show this help message
  --version, -v   Show version information
  --examples      Show example programs

Examples:
  devlang hello.dev
  devlang myprogram.dev

File Extension:
  DevLang files use the .dev extension

Documentation:
  https://github.com/siddharth-1118/devlang

Keywords:
  func/function - Define functions
  when/otherwise - Conditionals
  loop/repeat - Loops
  show/display - Print output
  ask/get - Get input
  yes/no - True/False
  stop/skip - Break/Continue

Happy coding! 🚀
"""
    print(help_text)

def show_examples():
    """Show example DevLang programs."""
    examples = """
DevLang Example Programs:

1. Hello World:
   show("Hello, World!")

2. Variables and Math:
   x = 10
   y = 20
   show("Sum is:", x + y)

3. Functions:
   func add(a, b):
       return a + b
   
   result = add(5, 3)
   show(result)

4. Conditionals:
   age = 18
   when age >= 18:
       show("Adult")
   otherwise:
       show("Minor")

5. Loops:
   loop i in range(5):
       show(i)
   
   x = 0
   repeat x < 5:
       show(x)
       x = x + 1

6. User Input:
   name = ask("Enter your name: ")
   show("Hello", name)

7. Lists:
   numbers = [1, 2, 3, 4, 5]
   loop num in numbers:
       show(num)

8. Classes:
   class Person:
       func __init__(this, name):
           this.name = name
       
       func greet(this):
           show("Hello, I am", this.name)
   
   p = Person("Alice")
   p.greet()

For more examples, visit:
https://github.com/siddharth-1118/devlang/tree/main/examples
"""
    print(examples)

def main():
    """Main entry point for DevLang."""
    if len(sys.argv) < 2:
        print(f"DevLang Programming Language v{VERSION}")
        print("Usage: devlang <file.dev>")
        print("       devlang --help")
        sys.exit(0)
    
    arg = sys.argv[1]
    
    if arg in ['--help', '-h', 'help']:
        show_help()
        sys.exit(0)
    
    if arg in ['--version', '-v', 'version']:
        print(f"DevLang v{VERSION}")
        print("A simple, intuitive programming language for developers")
        print("GitHub: https://github.com/siddharth-1118/devlang")
        sys.exit(0)
    
    if arg in ['--examples', '-e', 'examples']:
        show_examples()
        sys.exit(0)
    
    # Run the DevLang file
    run_devlang_file(arg)

if __name__ == "__main__":
    main()
