"""Write the judged Node.js program to entry.txt.

The embedded program below cleans a JSON array of records:
it keeps the first record per ``id`` (later duplicates are dropped
even when their other fields differ), sorts the survivors by
ascending numeric ``id`` (so negatives come before zero and
positives), and writes the result as JSON while preserving every
field of each surviving record untouched. Keeping the program text
in one literal makes the output deterministic: every run writes
exactly the same bytes, with no timestamps or environment leakage.
"""

import os

CODE = r'''// JSON cleanup: keep the first record per id, sort by numeric id.
// Reads a JSON array of objects from stdin, writes the cleaned
// JSON array to stdout. Node 22, standard library only, no deps.
import { readFileSync } from 'node:fs';

const text = readFileSync(0, 'utf8'); // all of stdin, synchronously
const rows = text.trim() ? JSON.parse(text) : [];

const seen = new Set();
const out = [];
for (const row of rows) {
  const n = seen.size;
  seen.add(row.id); // one hash lookup per record
  if (seen.size > n) out.push(row); // first record per id wins
}

out.sort((a, b) => a.id - b.id); // numeric: negatives sort first
process.stdout.write(JSON.stringify(out) + '\n');
'''

# The harness sets MAKEFUN_OUTPUT_DIR; /output is the documented
# default when it does not. Create the directory if needed so a fresh
# run cannot fail just because the output folder is missing.
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
entry_path = os.path.join(output_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8", newline="\n") as entry_file:
    entry_file.write(CODE)
