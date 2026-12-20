import os

ENTRY = (
    "Sorry, I can't come in \u2014 my fever promoted my blanket "
    "to manager, and it just denied my leave request."
)


def main():
    # Gate: one line, 1-160 characters.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
