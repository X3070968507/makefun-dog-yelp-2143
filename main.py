"""Emit the household review from the resident dog."""

from os import environ, makedirs
from os.path import join

REVIEW = (
    "4 stars: He groans at my 6 a.m. breakfast alarm, then lets toast "
    "crumbs snow into my bowl; still, my sofa dent stays pre-warmed and "
    "every stepped-on paw gets an apology, so I stay."
)


def destination() -> str:
    folder = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(folder, exist_ok=True)
    return join(folder, "entry.txt")


def checked_review() -> str:
    # The gate wants exactly one line, so guard both bounds here.
    if REVIEW.strip() != REVIEW:
        raise ValueError("review carries stray whitespace")
    return REVIEW


def emit() -> None:
    text = checked_review()
    if not 1 <= len(text) <= 199:
        raise ValueError("review length out of range")
    if chr(10) in text:
        raise ValueError("review must stay on one line")
    with open(destination(), "w", encoding="utf-8") as sink:
        sink.write(text)
        sink.write(chr(10))


if __name__ == "__main__":
    emit()
