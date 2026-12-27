# Episode 1 · The Spreadsheet Monster: the prompts

These are the instructions I gave Claude, in order, plus the questions it asked me back. Copy them, swap in your own file, and follow along.

## 1. The brief
> Take this workbook, find everything that's broken, and turn it into a working app the team can use tomorrow. Version every file, keep the design light, and check the work before you say it works.

## 2. Audit first, change nothing
> Before you change anything, read every sheet and write an audit: every problem you find, with a count. Don't fix anything yet.

## 3. Ask before you guess
> List the decisions you can't make from the file alone. Ask me. If I don't answer, take the safest reading and flag every row you decided on your own.

Claude asked me:
1. Status is stored only as cell colour. What does yellow mean?
2. Some dates are ambiguous (03/04/2024). Read them as European, day first?
3. There's a stale copy of a sheet. Ignore it?

My answer: "go with safest".

## 4. Clean, then check your own work
> Clean the data. After each step, run a check that would catch your own mistakes (for example, ticket numbers must rise with the date). Show me the check before and after the fix.

## 5. Design the database
> Design a database with one table per real-world thing, linked by client. Normalise names, times and yes/no fields. Keep a flags column for every value you changed by assumption.

## 6. Build the app
> Build a single-page web app on top of it: a dashboard with the numbers that matter, searchable tables, a page per client, and a "Data checks" page listing every flagged row.

## Safety note
This episode uses sample data. With real client files, use a business plan that doesn't train on your data, and anonymise names and contact details first.
