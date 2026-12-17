import os

ENTRY = (
    "Formula: [Name], how [peer company] cut [costly problem] "
    "[number] in [time]\n"
    "Example: Maya, how BrightCart cut failed checkouts 14% in 30 days"
)


def validate(text):
    # Kit gate: /output/entry.txt is UTF-8 text of 1 to 280 characters,
    # not only white space. The task asks for under 40 words in total.
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if len(text.split()) >= 40:
        raise ValueError(f"entry must be under 40 words, got {len(text.split())}")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    lines = text.splitlines()
    if len(lines) != 2 or not lines[0].startswith("Formula: "):
        raise ValueError("first line must be the fill-in formula")
    if not lines[1].startswith("Example: "):
        raise ValueError("second line must be the filled example")
    for slot in ("[Name]", "[peer company]", "[costly problem]", "[number]", "[time]"):
        if slot not in lines[0]:
            raise ValueError(f"formula is missing slot {slot}")
    text.encode("utf-8")
    return text


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return path


def main():
    validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    try:
        path = write_entry(out_dir)
    except OSError:
        path = write_entry(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))
    print(path)
    print(ENTRY)
    print(len(ENTRY), "characters,", len(ENTRY.split()), "words")


if __name__ == "__main__":
    main()
