import csv
from datetime import date

CSV_FIELDS = ["id", "title", "done", "priority", "due"]


def compute_stats(tasks, today):
    total = len(tasks)
    done = sum(1 for t in tasks if t["done"])
    high_open = sum(
        1 for t in tasks if not t["done"] and t.get("priority") == "high"
    )
    overdue = sum(
        1
        for t in tasks
        if not t["done"] and t.get("due") and date.fromisoformat(t["due"]) < today
    )
    percent = round(done * 100 / total) if total else 0
    return {
        "total": total,
        "done": done,
        "todo": total - done,
        "percent": percent,
        "high_open": high_open,
        "overdue": overdue,
    }


def export_csv(tasks, path):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for t in tasks:
            writer.writerow(
                {
                    "id": t["id"],
                    "title": t["title"],
                    "done": "yes" if t["done"] else "no",
                    "priority": t.get("priority", "normal"),
                    "due": t.get("due", ""),
                }
            )
    return len(tasks)


def count_by_priority(tasks):
    counts = {"high": 0, "normal": 0, "low": 0}
    for t in tasks:
        p = t.get("priority", "normal")
        if p in counts:
            counts[p] += 1
    return counts


def overdue_tasks(tasks, today):
    return [
        t
        for t in tasks
        if not t["done"] and t.get("due") and date.fromisoformat(t["due"]) < today
    ]


def due_soon_tasks(tasks, today, days=3):
    result = []
    for t in tasks:
        if t["done"] or not t.get("due"):
            continue
        delta = (date.fromisoformat(t["due"]) - today).days
        if 0 <= delta <= days:
            result.append(t)
    return result


def completion_rate_by_priority(tasks):
    rates = {}
    for p in ("high", "normal", "low"):
        group = [t for t in tasks if t.get("priority", "normal") == p]
        if not group:
            rates[p] = 0
        else:
            done = sum(1 for t in group if t["done"])
            rates[p] = round(done * 100 / len(group))
    return rates


def overdue_count_by_priority(tasks, today):
    counts = {"high": 0, "normal": 0, "low": 0}
    for t in overdue_tasks(tasks, today):
        p = t.get("priority", "normal")
        if p in counts:
            counts[p] += 1
    return counts
