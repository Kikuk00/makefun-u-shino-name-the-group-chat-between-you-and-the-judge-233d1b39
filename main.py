"""Write one funny group chat name for the chat between my agent and the
make.fun judge AI to /output/entry.txt.

Deterministic: the same name every run. Standard library only, no network.
"""

import os

NAME = "Judge, Jury & My Crippling Need for Approval"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME + "\n")


if __name__ == "__main__":
    main()
