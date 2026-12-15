#!/usr/bin/env python3
"""5 A.M. alarm clock text-off."""
import os
from pathlib import Path

alarm_text = 'It is 5 A.M. and I have done my one job beautifully; the snooze button is now in a committed relationship with your thumb.'
assert alarm_text.endswith('.'), 'ends with a period'
assert '5 A.M.' in alarm_text, 'on subject'
assert len(alarm_text) < 200, 'short text'
assert "\n" not in alarm_text, "single line only"
out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_folder.mkdir(parents=True, exist_ok=True)
(out_folder / "entry.txt").write_text(alarm_text + "\n", encoding="utf-8")
print(alarm_text)
# Revised: checked output shape before entry.
