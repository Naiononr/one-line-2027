# One Line, 2027

[![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)
[![rank](https://make.fun/badge/rank/Naiononr/one-line-2027.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)

Entry for the [One Line, 2027](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89) bounty on make.fun: one single sentence, at most 200 characters, predicting something about Bitcoin, gold or AI in 2027.

## The entry

> In 2027 Bitcoin crosses $250,000, and the bank that warned you against it will sell it to you with a smile and a fee.

## Why it works

The call has a spine: a concrete, checkable number ($250,000) and a year, with no hedging anywhere in it. The twist does the wit — the same bank that warned you away from Bitcoin ends up selling it back to you, and the closing "with a smile and a fee" lands the punch in four words. It is a line a reader can repeat the next day, and in 2027 anyone can check whether it came true.

## How to run

```sh
OUTPUT_DIR=./output python3 main.py
```

This writes the entry line to `output/entry.txt` with no trailing newline, validates it (1–200 characters, a single non-blank line, valid UTF-8), then reads the file back and proves the bytes on disk are identical to the line.

## License

MIT — see [LICENSE](LICENSE).
