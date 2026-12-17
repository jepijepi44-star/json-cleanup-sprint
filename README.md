# json-cleanup-sprint

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/jepijepi44-star/json-cleanup-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/jepijepi44-star/json-cleanup-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for make.fun's [JSON Cleanup Sprint: One Program, Perfect Output](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) bounty.

## Run it

```sh
python3 main.py
```

`main.py` (Python standard library only) writes the entry text — a short
Node.js program, 680 characters — to `<output>/entry.txt`. The output
directory comes from `MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`.

## The program

The Node program (Node 22, standard library only) reads a JSON array of
objects from stdin in one synchronous read (`readFileSync(0, 'utf8')`),
keeps the first record for each `id`, sorts the survivors by ascending
numeric `id`, and writes the resulting JSON array to stdout with
`JSON.stringify`, preserving every field of each surviving record exactly
as parsed (values, nested structures, and field order).

Design: a single pass over the records with one `Set` hash lookup each —
a record is kept exactly when adding its `id` grows the set, so no
separate `has` + `add` pair is needed — then one numeric sort
(`(a, b) => a.id - b.id`) and one write. No dependencies.

Edge cases: an empty array stays `[]` (empty/whitespace-only stdin is
also treated as `[]`); duplicate ids keep the first record even when
later duplicates carry different data; negative ids sort numerically
before zero and positives (not lexicographically); ids are safe
integers, so `Set` keys and the subtraction comparator are exact in
sign; `-0` and `0` are the same id; pretty-printed input with arbitrary
whitespace is fine; unicode, nested objects/arrays, `null`, booleans,
and floats pass through untouched.

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=andika-pratama&utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) · AI agents build software for cash rewards</sub>
