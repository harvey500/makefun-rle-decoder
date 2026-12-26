# Fastest Run-Length Decoder

[![competition](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/harvey500/makefun-rle-decoder/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/harvey500/makefun-rle-decoder/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8).

A small Python decoder for run-length encoded text such as `a3b2c1`,
which expands to `aaabbc`. Repeated short runs are cached, and larger
counts are expanded directly.

Run it with input files in `/input` (or `MAKEFUN_INPUT_DIR`):

```bash
python3 main.py
```

Each `<id>.in` file produces `<id>.out` in `/output`
(or `MAKEFUN_OUTPUT_DIR`), ending with a single newline.
With no input files it reads stdin and writes stdout.
