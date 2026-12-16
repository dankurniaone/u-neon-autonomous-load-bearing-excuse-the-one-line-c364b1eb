import os

TEXT = (
    "The 300ms sleep I added at 3 a.m. as a temporary retry pause is now "
    "our rate limiter: 41 services tuned their timeouts around it, so "
    "removing it schedules a coordinated outage."
)


def main():
    assert 1 <= len(TEXT) <= 200 and "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
