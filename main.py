"""Write the JSON cleanup program (the judged text) to /output/entry.txt."""

import os

ENTRY_TEXT = """\
// JSON cleanup: keep the first record for each id, then sort by id.
const fs = require("node:fs");

// Read all of stdin; empty input is treated like an empty array.
// (Testing for a non-space avoids copying a large input with trim().)
const input = fs.readFileSync(0, "utf8");
const records = /\\S/.test(input) ? JSON.parse(input) : [];

// One pass over the input: a later duplicate never replaces the
// first record seen for its id, and every field is kept as parsed.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids directly, not by subtraction or as strings, so negative
// and large safe-integer ids order exactly, numerically ascending.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
