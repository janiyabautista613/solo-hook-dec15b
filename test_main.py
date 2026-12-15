# SPDX-License-Identifier: MIT
import os
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
    subprocess.run([sys.executable, "main.py"], check=True, env=env,
                   cwd=Path(__file__).parent)
    text = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
    assert 1 <= len(text) <= 120, len(text)
    assert text.strip() and "\n" not in text
    assert "solo" in text.lower() and "AI bounty" in text
    print(f"OK {len(text)} chars: {text}")
