import os

TEXT = (
    "214 releases have shipped from a :rocket: reaction in #general "
    "since 2021, so renaming that emoji would retire our only trusted "
    "deploy button."
)


def main():
    assert 1 <= len(TEXT) <= 200
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
