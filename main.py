from pathlib import Path

TEXT = "I bump into furniture when I get nervous and panic at cliff edges, but I will fall hard for the first rug that treats me right."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(TEXT, encoding="utf-8")
