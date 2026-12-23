"""Write the elevator's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I stopped between 6 and 7 because the man in 9B jabs my "
    "already-lit button every morning, and today I wanted him to "
    "know how waiting for nothing feels."
)


def check_gate(text):
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be exactly one line"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"


def destination():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    check_gate(LINE)
    path = destination()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
