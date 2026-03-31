#!/usr/bin/env python3
import argparse
import datetime as dt
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICY_PATH = ROOT / "automation" / "reminder_policy.json"
STATE_PATH = ROOT / "automation" / "reminder_state.json"
NEXT_ACTIONS = ROOT / "next-actions.md"
CALENDAR = ROOT / "calendar.md"

TASK_RE = re.compile(r"^- \[ \] (.+)$")
DUE_RE = re.compile(r"due:(\d{4}-\d{2}-\d{2})")
PRIORITY_RE = re.compile(r"\((P[123])\)")
CAL_RE = re.compile(r"^\s*-\s*(\d{4}-\d{2}-\d{2})(?:\s+(\d{2}:\d{2}))?\s+—\s+\[ \]\s+(.+)$")


def load_json(path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text())
    except Exception:
        return default


def now_local(tz="Asia/Saigon"):
    # Lightweight tz handling for fixed UTC+7 in this environment.
    return dt.datetime.utcnow() + dt.timedelta(hours=7)


def parse_next_actions():
    tasks = []
    if not NEXT_ACTIONS.exists():
        return tasks

    context = "@any"
    for line in NEXT_ACTIONS.read_text().splitlines():
        if line.startswith("## @"):
            context = line.replace("## ", "").strip()
            continue

        m = TASK_RE.match(line.strip())
        if not m:
            continue

        body = m.group(1).strip()
        due = None
        priority = "P3"

        due_m = DUE_RE.search(body)
        if due_m:
            due = due_m.group(1)

        pri_m = PRIORITY_RE.search(body)
        if pri_m:
            priority = pri_m.group(1)

        tasks.append({
            "source": "next-actions",
            "text": body,
            "context": context,
            "due": due,
            "priority": priority,
        })
    return tasks


def parse_calendar():
    items = []
    if not CALENDAR.exists():
        return items

    for line in CALENDAR.read_text().splitlines():
        m = CAL_RE.match(line)
        if not m:
            continue
        d, t, text = m.groups()
        t = t or "09:00"
        items.append({
            "source": "calendar",
            "text": text.strip(),
            "date": d,
            "time": t,
        })
    return items


def score_task(task, today):
    score = 0
    pri = task.get("priority", "P3")
    score += {"P1": 30, "P2": 20, "P3": 10}.get(pri, 10)

    due = task.get("due")
    if due:
        d = dt.date.fromisoformat(due)
        delta = (d - today).days
        if delta < 0:
            score += 40
        elif delta == 0:
            score += 35
        elif delta <= 2:
            score += 25
        elif delta <= 7:
            score += 10

    return score


def hours_to_event(date_str, time_str, now_dt):
    event = dt.datetime.fromisoformat(f"{date_str} {time_str}:00")
    return (event - now_dt).total_seconds() / 3600


def build_message(policy, now_dt, tasks, cal_items):
    today = now_dt.date()
    max_top = policy.get("maxTopItems", 3)
    urgent_h = policy.get("urgentThresholdHours", 48)

    ranked = sorted(tasks, key=lambda t: score_task(t, today), reverse=True)
    top = ranked[:max_top]

    urgent = []
    for t in tasks:
        due = t.get("due")
        if not due:
            continue
        hrs = (dt.datetime.fromisoformat(due + " 23:59:00") - now_dt).total_seconds() / 3600
        if hrs <= urgent_h:
            urgent.append((hrs, t))
    urgent.sort(key=lambda x: x[0])

    upcoming = []
    for c in cal_items:
        hrs = hours_to_event(c["date"], c["time"], now_dt)
        if 0 <= hrs <= 24:
            upcoming.append((hrs, c))
    upcoming.sort(key=lambda x: x[0])

    lines = []
    lines.append(f"🧭 GTD check-in {now_dt.strftime('%H:%M %d-%m-%Y')}")

    if top:
        lines.append("- Top ưu tiên:")
        for t in top:
            lines.append(f"  • {t['text']}")

    if urgent:
        lines.append("- Urgent (<48h):")
        for _, t in urgent[:3]:
            lines.append(f"  • {t['text']}")

    if upcoming:
        lines.append("- Lịch 24h tới:")
        for _, c in upcoming[:3]:
            lines.append(f"  • {c['date']} {c['time']} — {c['text']}")

    hhm = now_dt.strftime("%H:%M")
    if "08:30" <= hhm <= "09:00":
        lines.append("- Nhắc nhẹ: 09:00–10:00 là deep work block, ưu tiên 1 việc P1.")

    if len(lines) == 1:
        lines.append("- Hôm nay chưa có task mở. Nếu có việc mới, cứ quăng vào inbox nhé Boss.")

    return "\n".join(lines)


def should_send(policy, now_dt, state):
    quiet = policy.get("quietHours", {})
    start = quiet.get("start", "23:00")
    end = quiet.get("end", "07:00")
    now_hm = now_dt.strftime("%H:%M")

    # Quiet window across midnight
    in_quiet = (now_hm >= start) or (now_hm < end)
    if in_quiet:
        return False, "quiet-hours"

    dedupe_h = policy.get("dedupeHours", 3)
    last = state.get("lastSentAt")
    if last:
        last_dt = dt.datetime.fromisoformat(last)
        if (now_dt - last_dt).total_seconds() < dedupe_h * 3600:
            return False, "dedupe"

    return True, "ok"


def main():
    parser = argparse.ArgumentParser(description="Generate GTD reminder text")
    parser.add_argument("--force", action="store_true", help="Bypass dedupe/quiet-hour checks")
    parser.add_argument("--print-only", action="store_true", help="Only print generated message")
    args = parser.parse_args()

    policy = load_json(POLICY_PATH, {})
    state = load_json(STATE_PATH, {})
    now_dt = now_local(policy.get("timezone", "Asia/Saigon"))

    if not args.force:
        ok, reason = should_send(policy, now_dt, state)
        if not ok:
            print(f"SKIP:{reason}")
            return

    tasks = parse_next_actions()
    cal_items = parse_calendar()
    msg = build_message(policy, now_dt, tasks, cal_items)

    print(msg)

    if not args.print_only:
        state["lastSentAt"] = now_dt.isoformat(timespec="seconds")
        STATE_PATH.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
