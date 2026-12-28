# DSA tracker

A study tracker for data structures and algorithms practice, built as one plain HTML page with no build step.

## What it does

- **Today:** the next problem, this week at a glance, and what is due
- **Cards:** flashcards that ask for a problem's trigger and key idea before showing the answer
- **Topics:** a page for each of 19 topics with notes (summary, logic, C++ syntax, a template and common mistakes) and problems (importance, key points and code)
- **Calendar:** revisions spaced at 1, 7, 30 and 90 days, based on how each attempt went
- **Targets and messages:** goals with automatic progress, and a place to write down doubts

## Where data is stored

GitHub is the database. Everything lives in one file, `data.json`, on this repo's [`data` branch](../../tree/data). Each change on the site becomes a commit there, so there is a full history and every connected device sees the same data.

- **Viewing** needs no login.
- **Saving** needs a GitHub fine-grained token, entered once per device with **Connect GitHub**. Limit it to this repository with only **Contents: Read and write**. It is kept in that browser and sent only to GitHub.
- If two devices save at the same time, the page takes the newest file and applies its own change on top.

The repo is public, so anything saved in the tracker is public too.

When the same page runs as a Claude artifact, it uses the artifact's own database instead.

## Run it

```
python -m http.server 8000
```

Then open http://localhost:8000. To use your own copy, change `REPO` near the end of `index.html`.
