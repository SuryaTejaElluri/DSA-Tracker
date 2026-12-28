"""Rebuild the daily revision plan in data.json.

Each day gets either 1 medium (or hard) + 1 easy, or 3 easy questions, chosen
only from solved problems. A problem never comes back before its gap is over:
1, 7, 30 or 90 days after the last attempt, depending on how it went.

  python plan.py                                   plan from tomorrow
  python plan.py --start 2027-01-04
  python plan.py --focus binary-search 2027-01-04 2027-01-10
  python plan.py --no-focus                        forget saved focus weeks

During a focus week, only that topic's questions are used, even if they aren't
due yet. If the topic runs out of questions, those days stay lighter.
"""
import argparse
import json
from datetime import date, timedelta

GAPS = [1, 7, 30, 90]
CYCLE = date(2026, 12, 29)  # every third day from here is a 3-easy day


def due(p):
    """The first day a problem may be revised again."""
    if not p.get("history"):
        return date.min
    return date.fromisoformat(p["history"][-1]["d"]) + timedelta(GAPS[p.get("step", 0)])


def in_topic(p, topic):
    return p["topic"] == topic or topic in p.get("also", [])


def rebuild(data, start, focus):
    pool = {k: p for k, p in data.items() if k.startswith("problems/") and p["status"] == "solved"}
    plan, day = {}, start
    while pool and (day - start).days < 400:
        iso = day.isoformat()
        topic = next((f["topic"] for f in focus if f["from"] <= iso <= f["to"]), None)
        ready = [k for k, p in pool.items() if (in_topic(p, topic) if topic else due(p) <= day)]
        ready.sort(key=lambda k: (-pool[k].get("imp", 0), due(pool[k]), pool[k].get("created", 0), k))
        easy = [k for k in ready if pool[k]["diff"] == "Easy"]
        hard = [k for k in ready if pool[k]["diff"] != "Easy"]
        easy_day = (day - CYCLE).days % 3 == 2 and len(easy) >= 3 and len(easy) - 3 >= len(hard)
        picks = easy[:3] if easy_day or not hard else hard[:1] + easy[:1]
        for k in picks:
            pool.pop(k)["next"] = iso
        if picks:
            plan[iso] = picks
        day += timedelta(1)
    return plan


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--file", default="data.json")
    a.add_argument("--start", type=date.fromisoformat, default=date.today() + timedelta(1))
    a.add_argument("--focus", nargs=3, metavar=("TOPIC", "FROM", "TO"))
    a.add_argument("--no-focus", action="store_true")
    o = a.parse_args()
    with open(o.file, encoding="utf8") as f:
        data = json.load(f)
    saved = data.setdefault("plan/current", {"focus": []})
    if o.no_focus:
        saved["focus"] = []
    if o.focus:
        topic, first, last = o.focus
        if "topics/" + topic not in data:
            a.error("unknown topic " + topic)
        date.fromisoformat(first), date.fromisoformat(last)
        saved["focus"] = [f for f in saved["focus"] if f["to"] < first or f["from"] > last]
        saved["focus"].append({"topic": topic, "from": first, "to": last})
    plan = rebuild(data, o.start, saved["focus"])
    with open(o.file, "w", encoding="utf8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    for d, ks in plan.items():
        print(d, ", ".join(f'{data[k]["title"]} ({data[k]["diff"]})' for k in ks))


if __name__ == "__main__":
    main()
