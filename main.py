"""Morning lie entry for make.fun.

Writes one sentence (240 characters or fewer): the small lie told
every morning, to entry.txt in the output directory.
"""
import os
from pathlib import Path

LINE = (
    "I tell myself I'll open the document for just five minutes, "
    "as if five minutes has ever once stayed five minutes and not "
    "quietly become the whole morning."
)
MAX_CHARS = 240


def main() -> int:
    assert 1 <= len(LINE) <= MAX_CHARS
    assert "\n" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
