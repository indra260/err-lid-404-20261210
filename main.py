"""Write the one-sentence real-life error message to /output/entry.txt."""

import os

LINE = (
    "ERR_LID_404: matching Tupperware lid not found; "
    "37 containers remain, all emotionally unavailable."
)


def main() -> None:
    # Gate guard: one sentence, 1-180 characters, at most 25 words.
    assert "\n" not in LINE and 1 <= len(LINE) <= 180 and LINE.strip()
    assert len(LINE.split()) <= 25 and LINE.count(".") == 1
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
