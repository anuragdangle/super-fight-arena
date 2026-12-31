"""Daily autopilot: append one dated line to DAILY_LOG.md."""
from datetime import date, timezone, datetime

FOCUS = [
    "fighter balance and move tuning",
    "new meme special ideas",
    "arena polish and lighting",
    "CPU AI improvements",
    "sound and effects",
    "mobile controls",
    "performance",
]

def main():
    today = datetime.now(timezone.utc).date()
    focus = FOCUS[today.toordinal() % len(FOCUS)]
    line = f"- {today.isoformat()} — Super Fight Arena daily update: {focus}\n"
    with open("DAILY_LOG.md", "a", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()
