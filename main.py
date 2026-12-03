"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes one plain-text review to /output/entry.txt: a disappointed alien
tourist's one-star review of planet Earth, at most two sentences.

The text is fixed and deterministic: the same bytes on every run, no
randomness, no network, no input files, standard library only.
"""

import os

LINE = (
    "The gravity is set far too high for a tourist, my luggage gained "
    "weight overnight, and the front desk insists the setting cannot be "
    "changed. One star; the view was not worth the knees."
)

# The gate: entry.txt must be UTF-8 text of 1 to 250 characters,
# not only whitespace, and at most two sentences.
# Sentence 1 logs the grievance (gravity as a broken hotel amenity);
# sentence 2 is the published verdict.
assert 1 <= len(LINE) <= 250, f"entry line is {len(LINE)} chars"
assert LINE.strip() == LINE and "\n" not in LINE
assert "!" not in LINE
assert LINE.count(".") == 2, f"expected 2 sentences, got {LINE.count('.')} periods"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file is exactly the one review.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
