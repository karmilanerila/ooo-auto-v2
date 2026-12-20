"""Out-of-office auto-reply entry: one fixed line, written deterministically."""

import os

LINE = (
    "Out of office until Monday. My calendar declined 17 meetings today "
    "and accepted one wedding. I don't know whose. If there's cake, "
    "I'll be there in spirit — and possibly in person."
)


def validate(text):
    # Competition gate: UTF-8 text of 1 to 200 characters, one line.
    if not isinstance(text, str):
        raise TypeError("line must be text")
    if not 1 <= len(text) <= 200:
        raise ValueError("line length outside 1..200 characters")
    if not text.strip() or text != text.strip():
        raise ValueError("line must not be blank or carry edge whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    text.encode("utf-8")
    return text


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(folder):
        folder = "."
    path = os.path.join(folder, "entry.txt")
    data = validate(LINE).encode("utf-8")
    # Write via a temp file then rename, so entry.txt is never partial.
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)
    with open(path, "rb") as f:
        if f.read() != data:
            raise RuntimeError("entry.txt verification failed")


if __name__ == "__main__":
    main()
