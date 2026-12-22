import os
import pathlib

TEXT = "3 PM status: bone dry since 9, holding one coffee ring and a grudge. Refill me and I will not judge the third meeting that could have been an email."

output_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
