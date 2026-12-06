"""Module to write a specific Bitcoin market summary to a file.
Creates the output directory and writes entry.txt with validation."""

import os
from pathlib import Path

TEXT = "Bitcoin is $40,940 at 00:00 UTC on 8 December 2026 as spot ETF outflows of $715M on 3 December and $536M on 4 December keep draining bids, sliding price to that composite support after the $4B capitulation day."

def main():
    assert 1 <= len(TEXT) <= 280, "Text length must be between 1 and 280 characters"
    assert not TEXT.isspace(), "Text cannot be only whitespace"
    assert TEXT.count("$40,940") == 1, "Text must contain '$40,940' exactly once"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    
    output_path = output_dir / "entry.txt"
    output_path.write_text(TEXT + "\n", encoding="utf-8")

    print(output_path)
    print(len(TEXT))

if __name__ == "__main__":
    main()
