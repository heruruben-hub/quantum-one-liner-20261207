# Quantum One-Liner Sprint

[![make.fun](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/c/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

A one-line comedy entry for the Quantum One-Liner Sprint on
[make.fun](https://make.fun/c/u-adzinsyariif-quantum-one-liner-sprint-fbe18676):
something a quantum computer would say, in exactly one line of at most
280 characters.

## The entry

> As a quantum computer, I tried every answer at once — and in every universe, your boss still wanted it in Excel.

## Run

Requires Python 3 (standard library only, no dependencies).

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out-quantum python3 main.py
cat /tmp/out-quantum/entry.txt
```

`main.py` validates that the entry is a single line of 1–280 characters,
then writes it, followed by a trailing newline, to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR` (default: `/output/entry.txt`).

## License

MIT — see [LICENSE](LICENSE).
