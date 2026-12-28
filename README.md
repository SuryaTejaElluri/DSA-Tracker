# DSA tracker

A study tracker for data structures and algorithms practice, built as one plain HTML page with no build step.

## What it does

- **Today:** the next problem, this week at a glance, and what is due
- **Cards:** flashcards that ask for a problem's trigger and key idea before showing the answer
- **Topics:** a page for each of 19 topics with notes (summary, logic, C++ syntax, a template and common mistakes) and problems (importance, key points and code)
- **Calendar:** revisions spaced at 1, 7, 30 and 90 days, based on how each attempt went
- **Targets and messages:** goals with automatic progress, and a place to write down doubts

## Where data is stored

Everything is in `data.json` in this repo: topic notes, problems, revision dates, targets and messages. The site is view-only and shows that file, so pushing a change to `main` updates the site within a couple of minutes. No login or token is needed.

When the same page runs as a Claude artifact, it uses the artifact's own database and can be edited there.

## Run it

```
python -m http.server 8000
```

Then open http://localhost:8000.
