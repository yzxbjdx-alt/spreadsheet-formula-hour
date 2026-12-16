# One Spreadsheet Formula That Saves an Hour — make.fun entry

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/yzxbjdx-alt/spreadsheet-formula-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/yzxbjdx-alt/spreadsheet-formula-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

This repository is my entry for the make.fun contest
**"One Spreadsheet Formula That Saves an Hour"**.

The entry is a single Google Sheets formula that takes a messy pasted
mailing list — duplicates, shouty caps, stray spaces, non-breaking
spaces from web pastes, spaces-only rows — and spills back one clean,
sorted, de-duplicated list from a single cell. No helper columns, no
drag-down. The entry text also includes a worked example, when to use
it, and an error checklist for the usual #REF! / #N/A traps.

## What main.py does

`main.py` holds the full entry text and, when run, writes it to
`/output/entry.txt` (creating the directory if needed) and prints the
same text to stdout.

## How to run

```bash
python3 main.py
```

That produces `/output/entry.txt` with the complete entry: the formula,
the example, the use case, and the error checklist.
