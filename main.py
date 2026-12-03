"""Late Line, Big Laugh: the elevator stopped for one balloon at a time."""
import os, sys
ENTRY = "Sorry I'm late — my elevator stopped on every floor for a man moving one balloon at a time."
MAX_LEN = 140
REQUIRED_PARTS = ("elevator stopped on every floor", "one balloon at a time")
ENDING = "."
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    """Report a failed check and stop before any output is written."""
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(text):
    """Check the excuse is one clean, encodable line within the cap."""
    if text.strip() == "": reject("excuse is blank")
    if text != text.strip(): reject("excuse carries edge whitespace")
    if len(text) > MAX_LEN: reject(f"excuse runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in text): reject("excuse carries a control character")
    try: text.encode("utf-8")
    except UnicodeEncodeError: reject("excuse is not encodable as UTF-8")
def validate_marks(text):
    """Check the joke's required wording and its closing period survive."""
    for part in REQUIRED_PARTS:
        if part not in text: reject(f"excuse must keep {part}")
    if not text.endswith(ENDING): reject("excuse must close with a period")
def check_entry(text):
    """Run every entry check in order; the first failure rejects."""
    validate_shape(text); validate_marks(text)
def emit(path):
    """Write the expected entry bytes to the output path."""
    with open(path, "wb") as fh: fh.write(EXPECTED)
def confirm(path):
    """Read the output back and require an exact byte match."""
    with open(path, "rb") as fh: written = fh.read()
    if written != EXPECTED: reject("written bytes differ from entry")
def main():
    """Validate the entry, write it out, then confirm the bytes."""
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
