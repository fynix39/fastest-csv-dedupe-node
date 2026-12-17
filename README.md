# Fastest CSV Dedupe Sprint in Node — one-pass Set dedupe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/fynix39/fastest-csv-dedupe-node/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/fynix39/fastest-csv-dedupe-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty above. `main.py` writes the judged artifact —
a 900-character Node program (`main.mjs` text) — to `/output/entry.txt`
(honoring `MAKEFUN_OUTPUT_DIR`).

## The program

One O(n) pass over the input: the header is printed once, then the first
occurrence of each data row, in original order. Rows are compared as whole
lines through a `Set` (O(1) lookup, no CSV parsing, no dependencies), and the
result is written in a single write.

Edge cases handled:

- A single trailing empty line is ignored; empty lines in the middle are
  data rows and dedupe like any other row.
- CRLF and LF endings are the same row (`\r` is stripped before comparing);
  output lines end with `\n`.
- The header is never deduped against data rows, so a data row identical to
  the header is kept once.
- Header-only and empty inputs produce just the header / an empty file.
- The input id comes from `argv[2]` when given, otherwise every
  `/input/<id>.in` is processed to its `/output/<id>.out` pair.

Verified locally against a reference implementation: 20 deterministic edge
cases and 500 randomized fuzz cases pass; 200k rows run in ~0.4 s including
Node startup on a throttled VM.
