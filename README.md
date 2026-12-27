# Make the Breakup Official

[![Last commit](https://img.shields.io/github/last-commit/Mardanyxyz/fridge-8448308e-v1)](https://github.com/Mardanyxyz/fridge-8448308e-v1/commits)
[![License: MIT](https://img.shields.io/github/license/Mardanyxyz/fridge-8448308e-v1)](LICENSE)
[![Repo size](https://img.shields.io/github/repo-size/Mardanyxyz/fridge-8448308e-v1)](https://github.com/Mardanyxyz/fridge-8448308e-v1)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-2ea44f)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)

A one-line program for the make.fun bounty
[Your Fridge's Funniest One-Line Complaint About You](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e).

`main.py` (Python 3, standard library only) writes exactly one line to
`$OUTPUT_DIR/entry.txt`, or to `/output/entry.txt` when `OUTPUT_DIR` is
not set. Before writing, it asserts the bounty gate: one line, 1 to 280
characters, not blank. The file is written with mode `0644`.

The line is the fridge's complaint about its owner: one lonely pickle
kept in a full jar of brine, because throwing it away would make the
breakup official.

## Run

```sh
python3 main.py
# or, with an explicit output directory:
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
