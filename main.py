"""Write the smart fridge's 2 AM group-chat line to /output/entry.txt."""

import os

# The joke is built backwards from its last three words: the premise
# (fridge, family chat, fourth opening, 2 AM) is stated up front in
# chat-message shorthand, the cold glow and the pickles give it the
# specific 2 AM picture, and the turn — hoping a stare refreshes the
# contents into cake — lands only at the very end.
LINE = (
    "Fridge update, family chat: it's 2 AM, this is the fourth opening, "
    "and my cold glow still hasn't refreshed the pickles into cake."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
