# DSA tracker

A study tracker for data structures and algorithms practice, built as one plain HTML page with no build step.

## What it does

- **Today:** the next problem, this week at a glance, and what is due
- **Cards:** flashcards that ask for a problem's trigger and key idea before showing the answer
- **Topics:** a page for each of 19 topics with notes (summary, logic, C++ syntax, a template and common mistakes) and problems (importance, key points and code)
- **Calendar:** revisions spaced at 1, 7, 30 and 90 days, based on how each attempt went
- **Targets and messages:** goals with automatic progress, and a place to write down doubts

## Run it

```
python -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` directly also works, but the notes and problems in `data.json` won't load.

## Where data is stored

`data.json` holds the starting notes, solved problems and targets. Each item is added to the browser once, so later edits and deletions are kept.

Opened from a normal web host, the page saves changes in that browser's local storage. Nothing is sent to a server, so data does not sync between devices, and clearing the browser's site data deletes it. Use **Back up data** and **Restore from backup** at the bottom of the page to keep a copy or move to another device.

When the same page runs as a Claude artifact, it uses the artifact's database instead.
