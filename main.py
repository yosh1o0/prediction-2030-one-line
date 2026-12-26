"""One-line world prediction for everyday life in 2030.

Draft candidates:
1. In 2030, your fridge will judge your groceries before your doctor
   gets the chance.
2. Couples will argue less about money and more about whose AI
   assistant promised the other one's assistant they would both
   come to dinner.
3. By 2030, nobody will remember a password, but every door will
   remember everyone's face.

Candidate 2 is eerily plausible daily friction; candidate 1 is a
familiar smart-fridge gag and candidate 3 reads like a slogan.

Revision: candidate 2 explained the mechanism at length, so the
final line compresses it into four assistants politely confirming
a dinner nobody wanted, which is shorter and more quotable.
"""

import os
from pathlib import Path

LINE = (
    "By 2030, the hardest part of dinner plans will be four AI "
    "assistants politely confirming a restaurant none of their "
    "humans wanted."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
