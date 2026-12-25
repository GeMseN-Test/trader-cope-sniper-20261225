import os
from pathlib import Path

LINE = "Good news: I bought the exact top at 09:41, so the 47% drop proves I provided exit liquidity with money earmarked for rent."

def main() -> None:
    assert 88 <= len(LINE) <= 160, len(LINE)  # skill juri: 55-80% of 160
    assert "\n" not in LINE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(LINE)

if __name__ == "__main__":
    main()
