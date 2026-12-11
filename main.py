# Entry for make.fun "Restart Required to Update: The Honest One-Line Popup".
# One brutally honest restart notification, written verbatim to /output/entry.txt.
ENTRY = "Restart required to install updates. You clicked Save three seconds too late. We counted."

import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
