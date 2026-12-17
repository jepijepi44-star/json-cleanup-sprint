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

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(CODE)
