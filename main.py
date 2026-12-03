import os

LINE = "I have 1% left, which in laptop years means I am already a ghost haunting your unsaved tabs."


def get_line():
    return LINE


def validate_line(line):
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("line must not be whitespace only")
    return len(line.encode("utf-8"))


def write_entry(out_dir, line):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return path


def main():
    line = get_line()
    validate_line(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir, line)


if __name__ == "__main__":
    main()
