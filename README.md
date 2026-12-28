# DSA tracker

A study tracker for data structures and algorithms practice, built as one plain HTML page with no build step.

## What it does

- **Today:** the next problem, this week at a glance, and what is due
- **Cards:** flashcards that ask for a problem's trigger and key idea before showing the answer
- **Topics:** a page for each of 19 topics with a summary, logic, C++ syntax, a template and common mistakes, plus your solved problems grouped by pattern
- **Calendar:** revisions spaced at 1, 7, 30 and 90 days, based on how each attempt went
- **Targets and messages:** goals with automatic progress, and a place to write down doubts

## Run it

```
python -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` directly also works, but the topic notes in `topics.json` won't load.

## Where data is stored

Opened from a normal web host, the page saves everything in that browser's local storage. Nothing is sent to a server, so data does not sync between devices, and clearing the browser's site data deletes it. Use **Back up data** and **Restore from backup** at the bottom of the page to keep a copy or move to another device.

When the same page runs as a Claude artifact, it uses the artifact's database instead.
