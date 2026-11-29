from pathlib import Path

REVIEW = (
    "Four stars. Opens forty tabs, reads none, calls it research. "
    "Books a meeting to plan the meeting, then reschedules it. "
    "Still says thank you to the printer when it works. Would supervise again."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
