---
name: excel-to-dashboard
description: Turn a messy Excel workbook into a clean database and a working web dashboard, step by step, with an audit first, questions before guessing, self-checks and a flagged list of every assumption. Use when someone shares an .xlsx or .csv that has grown messy over years and wants it cleaned, understood or turned into an app.
---

# Excel to Dashboard

Made by Pavel Pravosud for the "End-to-End with Claude" series (episode 1). Free to use, MIT licence.

The rule behind every step: **never change data you have not understood, and never hide a guess.**

## Step 1: Audit, touch nothing
Read every sheet, including hidden rows, hidden sheets, merged cells, cell colours and comments. Write `audit.txt` with:
- sheets, row counts and what each sheet seems to hold
- duplicates (same entity spelled differently), with counts
- formats that mean the same thing (fees, times, names), with counts
- dates: every format found, and how many dates are **ambiguous** (03/04 could be 3 April or 4 March)
- information stored only as formatting (status as a cell colour, bold for totals)
- junk: total rows inside data, copies of sheets, notes and secrets in odd places (flag passwords, never copy them)

End with one number: problems found.

## Step 2: Ask before guessing
Ask the owner at most 3 to 5 short questions, only about things the file cannot answer:
- what each colour means
- the date convention (day first or month first)
- which of two copies of a sheet is the real one

If the owner is away or says "go with the safest reading", pick the most conservative choice for each question **and flag every row decided that way** in a `flags` column.

## Step 3: Clean, then check your own work
Write the cleaning as a script (Python with openpyxl or pandas) so it can be rerun. Then validate with a rule from the data itself, not from your assumptions. Good checks:
- numbers that should only go up (ticket numbers, invoice numbers) against their dates: an item dated far from its neighbours is suspicious
- totals before and after cleaning
- counts per status: "everything unknown" means a parsing bug, not a fact

When a check fails, find the cause, change the rule, rerun everything and show the before and after numbers (for example "44 out of sequence, then 0").

Common traps:
- colour codes stored with a different alpha prefix (`00C6EFCE` vs `FFC6EFCE`): compare the last 6 characters
- US dates typed into a European sheet: for each ambiguous date, choose the reading that fits the sequence
- one person spelled 10 ways: build a mapping table and show it

## Step 4: A proper database
Load the clean data into SQLite with one table per entity, linked by IDs. Keep the original row number and the `flags` column on every row, so any number in the app can be traced back to the file.

## Step 5: The app
Build a single-file HTML dashboard (data embedded as JSON, no server):
- a dashboard page with the 3 to 5 numbers that matter most (money at risk, things due soon, things overdue)
- one searchable, filterable page per entity
- a detail page per main entity (for example per client)
- a "checks" page listing every flagged assumption

Light design, readable at a glance. Every headline number must be clickable down to its rows.

## Step 6: Prove it
Before saying it works: open the app, click every page, compare 3 headline numbers with a manual count from the original file, and list anything not tested.

## Safety
Sample or anonymised data first. With real client files, use a business plan that does not train on your data, and remove names, emails and secrets before sharing.
