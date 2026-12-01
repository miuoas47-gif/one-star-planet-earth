"""One-Star Reviews of Planet Earth.

Writes a single plain-text line: the funniest one-star review of Planet
Earth that fits in under 160 characters. No arguments, no network, no
randomness: every run writes the exact same line.
"""

import os

REVIEW = (
    "One star. 4.5 billion years in beta and they still haven't patched "
    "the weather, nerfed the wasps, or answered a single support ticket."
)


def main():
    # The brief is the contract: one plain-text line, under 160 characters.
    assert REVIEW, "review must not be empty"
    assert "\n" not in REVIEW and "\r" not in REVIEW, "review must be one line"
    assert len(REVIEW) < 160, "review must fit in under 160 characters"
    assert REVIEW == REVIEW.strip(), "review must have no leading/trailing space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "review.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")
    os.chmod(path, 0o644)
    print(REVIEW)


if __name__ == "__main__":
    main()
