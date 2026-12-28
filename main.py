"""CSV column count: one field count per input line.

The scanner from the brief: a double-quote toggles the in-quotes flag,
except that a double-quote immediately followed by another double-quote
while inside quotes consumes both as one literal quote and leaves the
flag on. A comma while the flag is off separates two fields, so a line
has one more field than it has outside-quote commas (an empty line has
one field).

Counting commas by quote parity gives exactly the scanner's answer:
the only place the two models could differ is a doubled double-quote
inside quotes, and there the parity model toggles the flag twice on two
adjacent characters, ending where the scanner ends, with no comma in
between whose status could differ. So splitting a line at its
double-quotes and counting the commas in the even-indexed pieces
(the pieces that lie outside quotes) is the scanner, computed with
C-speed byte operations instead of a per-character Python loop.

Working on bytes is exact here: the only characters that mean anything
are the comma (U+002C), the double-quote (U+0022) and the LF line
ending (U+000A), all single bytes in UTF-8, and no multi-byte UTF-8
sequence contains any of those byte values. Every other character --
other scripts' commas and quotation marks, control characters, a
byte-order mark, NUL -- is just part of its line. Lines end at LF and
nowhere else, so the file is split on b"\\n" only (never splitlines,
which would also break at VT, FF, U+0085, U+2028 and friends).
"""

import os


def field_count(line):
    """Number of CSV fields in one line (bytes, without its LF)."""
    if not line:
        # An empty line is one empty field; skip the scans entirely.
        return 1
    if b'"' not in line:
        return line.count(b",") + 1
    pieces = line.split(b'"')
    # Even-indexed pieces lie outside quotes; odd ones inside.
    return b"".join(pieces[::2]).count(b",") + 1


def solve(data):
    """Answer bytes for one whole input file."""
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The trailing LF ends the last line; no further line follows it.
        # (A file ending in two LFs keeps its final empty line, because
        # only the one piece after the final LF is dropped.)
        lines.pop()
    out = []
    append = out.append
    # Field counts repeat heavily across lines, so cache the formatted
    # bytes per count instead of formatting every line from scratch.
    formatted = {}
    for line in lines:
        count = field_count(line)
        chunk = formatted.get(count)
        if chunk is None:
            chunk = formatted[count] = b"%d\n" % count
        append(chunk)
    return b"".join(out)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    names = sorted(os.listdir(input_dir))
    inputs = [name for name in names if name.endswith(".in")] or names
    for name in inputs:
        in_path = os.path.join(input_dir, name)
        if not os.path.isfile(in_path):
            continue
        with open(in_path, "rb") as handle:
            data = handle.read()
        stem = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
        out_path = os.path.join(output_dir, stem + ".out")
        with open(out_path, "wb") as handle:
            handle.write(solve(data))


if __name__ == "__main__":
    main()
