"""Best Excuse Wins — writes one funny excuse for missing a deadline."""

import os

LINE = "I met the deadline, but it met me back at the wrong office, three floors down, an hour late."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE, "line must be a single sentence"
    assert LINE.strip() == LINE and LINE.endswith("."), "line must be one trimmed sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
