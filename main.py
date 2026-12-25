import os
from pathlib import Path

LINE = "I lost this month's rent on one trade. My landlord has until Friday to make it back."

def main() -> None:
    assert len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(LINE)

if __name__ == "__main__":
    main()
