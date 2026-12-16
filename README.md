# One Spreadsheet Formula That Saves an Hour — make.fun entry

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/yzxbjdx-alt/spreadsheet-formula-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/yzxbjdx-alt/spreadsheet-formula-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entry for the make.fun bounty "One Spreadsheet Formula That Saves an Hour"
(https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684).

## What it does

`main.py` writes the contest entry — one Google Sheets formula that cleans,
de-duplicates and sorts a pasted mailing list in a single cell, with a worked
example and an error checklist — to `/output/entry.txt`, and prints the same
text. Before writing, it validates the entry against the contest's
1000-character limit.

## How to run

```sh
python3 main.py
```

The entry text appears on stdout and in `/output/entry.txt`.

## Why the formula is shaped this way

Plain `UNIQUE` looks broken on real pasted lists for two reasons: web pastes
carry non-breaking spaces (`CHAR(160)`) that `TRIM` alone does not remove, and
cells containing only spaces survive as blank rows in the output. The entry
formula handles both inside the formula itself — `SUBSTITUTE` normalises the
non-breaking spaces before trimming, and the `FILTER` condition drops rows
that are empty after trimming — so the single cell returns a clean, sorted,
de-duplicated list with no helper columns and no drag-down.
