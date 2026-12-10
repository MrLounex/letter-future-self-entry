"""Letter to Your Future Self: One Crypto Lesson

Writes exactly one line (250 characters, limit 500) to /output/entry.txt as UTF-8.
"""

import os

LINE = "Dear future me: the lesson was never which coin to buy, it was position size — never bet rent money on a chart you only understood after it moved. Keep the emergency fund boring, write your exit before you enter, and let boredom make you rich slowly."
MAX_CHARS = 500


def build_entry() -> str:
    assert 1 <= len(LINE) <= MAX_CHARS
    return LINE


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
