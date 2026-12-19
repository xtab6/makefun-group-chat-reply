"""Write the one reply that ends a heated group chat.

The judged text is a single message of 25 words or fewer: a mock-official
ruling that turns the argument into a group project nobody wants to present.
"""

import os

LINE = (
    "Official ruling, effective immediately: this argument is now a group "
    "project, everyone above "
    "presents first, deadline was yesterday, and the longest paragraph "
    "brings snacks."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
