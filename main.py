import os

ENTRY = (
    "Whoever left two drops: congrats, you've invented homeopathic "
    "coffee. The rest of us brewed a fresh pot and will call this "
    "a team-building exercise."
)
LIMIT = 180


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
