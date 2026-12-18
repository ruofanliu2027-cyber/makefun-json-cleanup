[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/ruofanliu2027-cyber/makefun-json-cleanup/rank.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/ruofanliu2027-cyber/makefun-json-cleanup/reward.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

# JSON Cleanup Sprint

Entry for the make.fun competition "JSON Cleanup Sprint: One Program,
Perfect Output". `main.py` writes the judged text — a Node.js 22
program (standard library only) — to `/output/entry.txt`.

The program reads a JSON array of objects from stdin, keeps the first
record for each `id` in a single pass with a `Map` (later duplicates,
whatever data they carry, are dropped; every field of the surviving
record is preserved as parsed), sorts the survivors by ascending
numeric `id` with a direct comparison so negative and large
safe-integer ids order exactly, and writes exactly the resulting JSON
array to stdout. An empty array (or empty input) yields `[]`.
