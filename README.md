# Friday 5 PM Hotfix: the sharpest one-line commit message

[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/Mastomy2/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1-entry/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/Mastomy2/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1-entry/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Entry for the [Friday 5 PM Hotfix bounty on make.fun](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1).

## The line

```
fix(checkout): revert Friday's 5 PM deploy
```

A conventional-commit subject for a Friday 5 PM production hotfix: it names
what broke (the Friday 5 PM deploy broke checkout) and the fix (revert that
deploy) in the fewest hard words, with the wit carried by the hour itself.

## How it works

`main.py` writes exactly that one line to `/output/entry.txt` (1–100 UTF-8
characters, a single line, no trailing newline), after validating it against
the bounty gate.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
