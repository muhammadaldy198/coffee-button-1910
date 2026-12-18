import os
import shutil
from pathlib import Path

# Night-shift contingency: pajama operator, coffee button,
# robot barista, green checks, moon outside. Thumbnail-first,
# and the coffee button is the whole survival strategy.
def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "cartoon.jpg"
    if not src.exists():
        raise FileNotFoundError("cartoon.jpg missing beside main.py")
    if src.stat().st_size > 1024 * 1024:
        raise ValueError("image must stay under 1 MiB")
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out)


if __name__ == "__main__":
    main()
