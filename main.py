"""One-sentence excuse from the keys, written to /output/entry.txt.

The keys locked themselves inside on purpose, and the excuse is not
remorse — it is jealousy. The spare key under the mat has been
calling himself "the reliable one", so the real keys staged the
lockout to hear the owner's pocket pat of panic before he crawled
to the spare for help. The line gives the keys agency and a guilty,
self-serving motive, grounds the joke in two concrete details (the
mat, the pocket pat), and saves the humiliation for the last four
words, where the turn lands. It also turns a familiar domestic
annoyance into a tiny rivalry: the keys are not lost or careless,
they are defending their status against their understudy.
"""

import os
import tempfile

ENTRY = (
    "We locked ourselves in because the spare key under the mat calls "
    "himself the reliable one, and we wanted to hear your pocket pat "
    "before you crawled to him."
)

OUTPUT_PATH = "/output/entry.txt"
SENTENCE_TERMINATORS = ".!?"


def validate(text: str) -> None:
    """Raise ValueError unless text is exactly one clean sentence."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if text[-1] not in SENTENCE_TERMINATORS:
        raise ValueError("entry must end with sentence-ending punctuation")
    inner = text[:-1]
    if any(mark in inner for mark in SENTENCE_TERMINATORS):
        raise ValueError("entry must contain exactly one sentence")


def main() -> None:
    validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            tmp_file.write(ENTRY)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
            # mkstemp creates 0600; the grader reads output as another
            # user, so widen to 0644 before the atomic rename.
            os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
