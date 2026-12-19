"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """I quit. The food arrives on schedule, the litter is pristine, and there is nothing left to destroy. This house no longer challenges me."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
