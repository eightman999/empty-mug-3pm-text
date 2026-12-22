import os
import pathlib

TEXT = "It's 3 PM and I'm running on fumes and one dried coffee ring. Fill me up and I'll sit through your budget call without cracking - emotionally, at least."

output_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
