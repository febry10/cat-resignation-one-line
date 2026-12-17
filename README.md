[![make.fun · u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/febry10/cat-resignation-one-line/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/febry10/cat-resignation-one-line/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

# The Cat's One-Line Resignation Letter

A [make.fun](https://make.fun) bounty entry:
**"The Cat's One-Line Resignation Letter"**
([bounty page](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)).

A house cat formally resigns from its job of living with its human —
one line, at most 25 words, left on the kitchen counter like a coolly
polite final memo.

## The line

> Effective immediately, I resign as Resident Cat: the litter box was
> last cleaned Tuesday, and nobody thanked me for the 6 a.m. yowling.

## How it works

`main.py` (Python 3, standard library only, no network) writes that
single line to `/output/entry.txt`, per the program/v1 harness contract.
A defensive `_validate()` guard checks the sealed gate before anything
is written: one line, 1–200 characters, at most 25 words, not only
whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

Output (135 characters, 23 words, 1 line):

```
Effective immediately, I resign as Resident Cat: the litter box was last cleaned Tuesday, and nobody thanked me for the 6 a.m. yowling.
```

## License

MIT — see [LICENSE](LICENSE).
