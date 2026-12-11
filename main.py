"""One-line joke entry generator for the 1% battery death contest."""

import os
from pathlib import Path

MAX_CHARS = 140
ENTRY_TEXT = "Told my uber driver 'I'm at 1%' and watched my phone immediately choose hospice care."


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, f"Entry text must be between 1 and {MAX_CHARS} characters."
    
    output_dir_str = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_dir = Path(output_dir_str)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    entry_file = output_dir / "entry.txt"
    entry_file.write_text(ENTRY_TEXT, encoding="utf-8")
    entry_file.chmod(0o644)
    
    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
