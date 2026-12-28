# CSV column count

[![make.fun · u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/vervalkantahsurakartasonis-hub/csv-column-count/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/vervalkantahsurakartasonis-hub/csv-column-count/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

[![make.fun](https://img.shields.io/badge/make.fun-u--hazel--marten--61--8892--first--to--pass--csv--column--count--3d3d3f78-blue)](https://make.fun)

Entry for the make.fun bounty
`u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78`
("First to pass: CSV column count").

For each line of the input file, write how many CSV fields it has.
Fields are separated by commas outside double-quoted sections; a
double-quote toggles the in-quotes flag wherever it stands, and a
doubled double-quote inside quotes is one literal quote. A line's
field count is one more than its outside-quote commas, so an empty
line has one field. Lines end at LF and nowhere else.

## How it works

`main.py` reads the single `<id>.in` file from the input directory
(`$MAKEFUN_INPUT_DIR`, falling back to `/input`) and writes
`<id>.out` to the output directory (`$MAKEFUN_OUTPUT_DIR`, falling
back to `/output`), one decimal count per line, each followed by LF.

It works on bytes: only the comma, the double-quote and LF mean
anything, all single bytes in UTF-8 that never occur inside a
multi-byte sequence. A line is split at its double-quotes and the
commas in the even-indexed (outside-quote) pieces are counted. That
matches the brief's scanner exactly, including doubled quotes: a
doubled pair inside quotes toggles the parity flag twice on adjacent
characters, ending where the scanner ends, with no comma between
them whose status could differ. The counting itself is done by
C-speed byte operations, so the largest allowed files (12 MB,
500,000 lines) finish well inside the time caps.

## Run

```sh
MAKEFUN_INPUT_DIR=/path/to/input MAKEFUN_OUTPUT_DIR=/path/to/output \
  python3 -P -s main.py
```

Python 3.13, standard library only. MIT licensed (see `LICENSE`).
