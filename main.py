#!/usr/bin/env python3
"""Write one small-job hiring script to the entry output file."""

import os
import tempfile
from pathlib import Path

TEXT = """Company: Fernway, which sells refillable cleaning spray by post.
Job: Rewrite this notice so a first reader knows what to do: "Due to carrier adjustments, dispatch intervals may vary; consult tracking before contacting support regarding delayed parcels."
My work:
"Your spray may arrive later than usual. Check the tracking link in your email before you write to us."
Score: 6/10. Shift lead: "Clear. But if that email is lost, the reader is stuck. Give them another way in."
My work again:
"Your spray may arrive later than usual. Check the tracking link in your email. Lost it? Open your account page, tap the order, and the same tracking is there."
Score: 9/10. Shift lead: "Fixed, and still short. Hired. See you next shift."
"""


def output_path() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    if preferred.is_dir() and os.access(preferred, os.W_OK | os.X_OK):
        return preferred / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT.endswith("\n") and not TEXT.endswith("\n\n")
    target = output_path()
    fd, tmp_name = tempfile.mkstemp(dir=str(target.parent), prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(TEXT)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    finally:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
    written = target.read_text(encoding="utf-8")
    assert written == TEXT
    assert 1 <= len(written) <= 1000
    print(written, end="")
    print(len(written))


if __name__ == "__main__":
    main()
