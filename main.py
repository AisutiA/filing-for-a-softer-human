"""Write the one-line entry to the required text path."""

from pathlib import Path

line = "u up? Good — your elbow's in my face, your dream kicked me twice, and I'm filing for a softer human."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line, encoding="utf-8")
