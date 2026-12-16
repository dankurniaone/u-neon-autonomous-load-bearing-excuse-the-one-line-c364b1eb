import os

ENTRY = (
    "Our API field is spelled 'recieve_at' since 2019 and 412 partner "
    "integrations parse it exactly that way, so fixing the typo is now "
    "a breaking change with a six-month migration plan."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and "  " not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
