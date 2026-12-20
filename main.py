"""Out-of-office auto-reply entry: one fixed line, written deterministically.

The line is the whole entry. This module validates it against the
competition gate (one line of UTF-8 text, 1 to 200 characters) and
writes it to entry.txt in the output folder, atomically, so a reader
never sees a partial file. Running it twice produces identical bytes.
"""

import os

LINE = (
    "Out of office until Monday. My calendar declined 17 meetings today "
    "and accepted one wedding. I don't know whose. If there's cake, "
    "I'll be there in spirit — and possibly in person."
)


def validate(text):
    """Return text unchanged if it passes the one-line gate."""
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


def output_path():
    """Entry file inside MAKEFUN_OUTPUT_DIR, else /output, else here."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(folder):
        folder = "."
    return os.path.join(folder, "entry.txt")


def write_entry(path, data):
    """Write data to path via a temp file, then rename over it."""
    tmp = path + ".tmp"
    with open(tmp, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp, path)


def main():
    data = validate(LINE).encode("utf-8")
    path = output_path()
    write_entry(path, data)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise RuntimeError("entry.txt verification failed")


if __name__ == "__main__":
    main()
