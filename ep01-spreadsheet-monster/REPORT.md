# Episode 1 · The Spreadsheet Monster: the report

What Claude found in one IT support company's Excel file, what it asked, what it fixed, and what the file was hiding.
Northgate IT Services and all its data are fictional sample data, made for this episode.

**The file:** `Northgate_IT_ALL_FINAL_v3_USE_THIS.xlsx` · 6 sheets · 2,421 rows · 6 years of edits.

## 1. The list of what's wrong (18 problems)

Claude read every sheet before changing anything. Script: `scripts/audit.py`.

| # | Sheet | Problem | Count |
|---|---|---|---|
| 1 | Clients | A merged title row sits above the real header | 1 |
| 2 | Clients | Hidden rows | 6 |
| 3 | Clients | The same client entered twice (typos, capitals, "S.L.") | 22 |
| 4 | Clients | Monthly fees written in different formats | 12 |
| 5 | Devices | Device status stored only as a cell colour | 620 |
| 6 | Devices | Warranty dates in different formats | 29 |
| 7 | Devices | Prices typed as text, so they can't be added up | 402 |
| 8 | Licences | Renewal status stored only as a cell colour | 430 |
| 9 | Licences | Seat counts typed as text | 45 |
| 10 | Tickets | Subtotal rows mixed into the data | 25 |
| 11 | Tickets | The same ticket number used twice | 7 |
| 12 | Tickets | Dates in different formats | 27 |
| 13 | Tickets | Unclear dates: is 03/04 the 3rd of April or the 4th of March? | 105 |
| 14 | Tickets | One technician's name written several ways | 13 |
| 15 | Tickets | Time spent written as 1h30, 90 min, 1,5 and so on | 9 |
| 16 | Tickets | "Billable" spelled in different ways | 6 |
| 17 | Workbook | An old copy of the Devices sheet that overlaps the real one | 300 |
| 18 | Workbook | A notes sheet with a broken formula and a hint that passwords live in a notebook | 1 |

## 2. The 3 questions Claude asked instead of guessing

1. Status is stored only as cell colour. What does yellow mean?
2. Some dates could be read two ways (03/04/2024). Read them as European, day first?
3. There's an old copy of the Devices sheet. Ignore it?

My answer: "Go with the safest reading." Claude marked every row it decided on its own.

## 3. Cleaning, and the mistake it caught itself

- **Duplicates:** 22 duplicate clients merged, so 178 rows became 154 real clients.
- **Dates:** after reading dates day first, Claude ran a check: ticket numbers must rise with the date. 44 tickets were out of order. They turned out to be US-style dates (month first). It fixed 33 of them, and the check then showed 0 out of order.
- **Its own mistake:** on the first try, every device and licence status came out as "unknown", because the colours were lost when the data was copied. Claude caught it in its own check, fixed the colour reading, and ran it again (see `scripts/clean_v1.py` and `scripts/clean_v2.py`).
- **People:** 13 spellings of technicians became 4 real people, with 1,174 hours logged.

## 4. From spreadsheet to app

- A small database with one table per real thing (clients, devices, licences, tickets), linked by client, plus a "flags" column on every value changed by assumption.
- A one-page web app: dashboard, searchable tables, a page per client, and a "Data checks" page listing every flagged row (`app/template.html`).

## 5. What the file was hiding

| Finding | Number |
|---|---|
| Software renewals overdue and not tracked | **€73,471 a year**, across 36 licences |
| Renewals due soon | 50 |
| Devices without warranty | 339 |
| Devices in repair, lost or retired | 95 |

## 6. Use it on your own file

The free skill is in `skills/excel-to-dashboard`. The exact prompts are in `PROMPTS.md`.
With real client files, use a business plan that doesn't train on your data, and anonymise names and contact details first.
