"""Write the dog's one-line text message for the make.fun entry."""

import os
from pathlib import Path

TEXT = "The puppy got a toy for sitting once. I've sat, stayed and fetched for six years. By my math, you owe me a house."

assert 1 <= len(TEXT) <= 160 and "\n" not in TEXT

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
