"""Cat's Out-of-Office entry.

The program writes a single auto-reply line, in the voice of a cat whose
owner has gone on vacation and left the house, the desk, and the inbox
under feline management.
"""

import os

# Draft line: the joke is the promotion. The cat has not merely noticed
# the owner's absence, it has taken the job, processed the mail the only
# way a cat processes anything important, and scheduled the follow-up
# around the one commitment it never misses.
REPLY = (
    "Auto-reply: my human is on vacation, so I'm acting manager. "
    "Your email has been received, sat on, and filed under my paw "
    "until further notice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REPLY)


if __name__ == "__main__":
    main()
