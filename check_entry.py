import os
import sys

def main():
    if len(sys.argv) > 1:
        base_dir = sys.argv[1]
    else:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        default_out = os.path.join(script_dir, 'out')
        if os.path.isdir(default_out):
            base_dir = default_out
        else:
            base_dir = '/output'

    entry_path = os.path.join(base_dir, 'entry.txt')

    if not os.path.exists(entry_path):
        print(f"Error: {entry_path} does not exist.", file=sys.stderr)
        sys.exit(1)

    try:
        with open(entry_path, 'rb') as f:
            raw_bytes = f.read()
    except Exception as e:
        print(f"Error reading {entry_path}: {e}", file=sys.stderr)
        sys.exit(1)

    if not raw_bytes.endswith(b'\n'):
        print("Error: File does not end with a newline.", file=sys.stderr)
        sys.exit(1)

    # Check for exactly one trailing newline
    if raw_bytes.endswith(b'\n\n') or not raw_bytes:
        print("Error: File must end with exactly one trailing newline.", file=sys.stderr)
        sys.exit(1)

    stripped_bytes = raw_bytes[:-1]

    if b'\n' in stripped_bytes or b'\r' in stripped_bytes:
        print("Error: Text contains multiple lines.", file=sys.stderr)
        sys.exit(1)

    try:
        text = stripped_bytes.decode('utf-8')
    except UnicodeDecodeError as e:
        print(f"Error: Text is not valid UTF-8: {e}", file=sys.stderr)
        sys.exit(1)

    if not (1 <= len(text) <= 280):
        print(f"Error: Length is {len(text)} characters (must be between 1 and 280).", file=sys.stderr)
        sys.exit(1)

    if not text.strip():
        print("Error: Text consists only of whitespace.", file=sys.stderr)
        sys.exit(1)

    target = "$40,940"
    count = text.count(target)
    if count != 1:
        print(f"Error: Price {target} appears {count} times (must appear exactly once).", file=sys.stderr)
        sys.exit(1)

    print(f"OK: {len(text)} chars, price {target}")
    sys.exit(0)

if __name__ == '__main__':
    main()
