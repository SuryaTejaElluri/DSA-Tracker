# DSA tracker

A study tracker for data structures and algorithms practice, built as one plain HTML page with no build step.

## What it does

- **Today:** what to revise today and this week at a glance
- **Cards:** flashcards that ask for a problem's trigger and key idea before showing the answer, for one category or for every solved problem
- **Topics:** a page for each of 19 topics with notes (summary, logic, C++ syntax, a template and common mistakes) and problems (importance, key points and code). A topic in focus also gets full revision notes and a list of suggested problems with links
- **Calendar and Targets:** one shared daily plan of 2-3 revision questions (3 easy, or 1 medium and 1 easy). After a missed day, the plan waits instead of piling up
- **Messages:** notes from the teacher

## Where data is stored

Everything is in `data.json` in this repo: topic notes, problems, revision dates and messages. The site is view-only and shows that file, so pushing a change to `main` updates the site within a couple of minutes. No login or token is needed.

When the same page runs as a Claude artifact, it uses the artifact's own database and can be edited there.

## Daily plan

`python plan.py` rebuilds the revision dates in `data.json`. A question returns after 1, 7, 30 or 90 days, depending on how the last attempt went. `python plan.py --focus binary-search 2027-01-04 2027-01-10` limits those days to one topic.

## Run it

```
python -m http.server 8000
```

Then open http://localhost:8000.
