"""Title: Garden Update

Drafts considered (GPT multi-draft, critique, judge rounds directed by me):
1. How do I take your grandmother out of this group text for one
   question about a boat. Grandpa - a whole marriage in one question.
2. Lady at CVS says Easter candy goes half price Monday. How set are
   you kids on Sunday. Grandpa - big laugh, but carries a brand name.
3. That was the best lasagna I ever had. You'll hear me say second
   best on Sunday. Love Grandpa - warm, subtler laugh.
4. Winner below: wildlife-report delivery, and "comes through" does
   the accusing so Grandpa never has to.

Revision note: first draft led with the $89 trail camera price; moving
the camera into the setup and ending on the 6:15 feeding pattern makes
the last detail the punchline instead of the receipt.
"""

import os
from pathlib import Path

ENTRY = (
    "Put the trail camera on my strawberry patch. Your grandmother "
    "comes through most mornings about 6:15. Grandpa"
)
LIMIT = 200


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT}, pattern documented, no accusation made)")


if __name__ == "__main__":
    main()
