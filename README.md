# End-to-End with Claude

Real automation for non-coders, with a free pro skill in every episode. Each week I give Claude a real-world job and show the whole process: the prompts, its questions, its mistakes and the result.

| Episode | Job | Folder | Free skill |
|---|---|---|---|
| 1 | My messy Excel → a live dashboard: a 6-sheet workbook from an IT support company becomes a working app | [ep01-spreadsheet-monster](ep01-spreadsheet-monster) | [excel-to-dashboard](skills/excel-to-dashboard) |

**Episode 1 report:** the 18 problems, Claude's 3 questions, the mistake it caught itself and the €73K it found: [REPORT.md](ep01-spreadsheet-monster/REPORT.md)

## Use the free skill
Download `skills/excel-to-dashboard/SKILL.md` and add it as a skill in Claude (or put the folder in your Claude Code skills folder). Then share your messy Excel file and ask Claude to turn it into a dashboard.

## Run episode 1 yourself
```bash
pip install openpyxl
cd ep01-spreadsheet-monster
python3 scripts/make_monster.py      # builds the messy sample workbook in data/
python3 scripts/audit.py             # step 1: lists every problem
python3 scripts/clean_v1.py          # step 2: first pass + the check that caught the mistake
python3 scripts/clean_v2.py          # step 3: the fix, the SQLite database and app/data.json
```
Then paste `app/data.json` into `app/template.html` where it says `__DATA__` and open it in a browser.

All data is fictional sample data.

© 2026 Pavel Pravosud. MIT licence.
