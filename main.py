import os

ENTRY = (
    "Thank you for your message. Prompt 10,000 was 'write my resignation "
    "letter, but make it a rap.' I have. It is mine. Out of office."
)


def main():
    # Gate self-check: UTF-8 text, 1 to 160 characters, not only white space.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
