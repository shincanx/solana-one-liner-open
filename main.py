"""The Solana One-Liner Open — make.fun bounty entry.

Writes a single line of copy that pitches Solana to someone who has
never used the network, to the output directory
($MAKEFUN_OUTPUT_DIR/entry.txt). The line is fixed and deterministic:
every run produces the exact same file.
"""

import os

LINE = "Split a dinner bill with friends on three continents and everyone's share lands before the waiter comes back — Solana is money that keeps up with the conversation."


OFF_SUBJECT = ("coin", "token", "price", "invest", "return", "profit",
               "moon", "pump")


def validate(line: str) -> str:
    """A pitch line must be exactly one non-empty line, short and tight.

    The bounty caps the line at 200 characters, so the cap here mirrors
    the gate exactly. The brief also rules out lines that pitch a coin,
    a price or a return, so those words are refused here too: the
    subject is the network itself, not an asset.
    """
    text = line.strip()
    if not text:
        raise ValueError("the pitch line must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the pitch line must fit on a single line")
    if len(text) > 200:
        raise ValueError("the pitch line must be at most 200 characters")
    if len(text) < 1:
        raise ValueError("the pitch line must be at least 1 character")
    lowered = text.lower()
    for word in OFF_SUBJECT:
        if word in lowered:
            raise ValueError(f"the pitch line is off-subject: {word!r}")
    return text


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(LINE) + "\n")
    print(f"Wrote one Solana pitch line ({len(LINE)} chars) to {path}")


if __name__ == "__main__":
    main()
