import os

LINE = "Auto-reply: your message is logged. Priority: normal. Category: haiku about a tax form, again. Response: no."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    if not out_dir:
        if os.path.isdir("/output") and os.access("/output", os.W_OK):
            out_dir = "/output"
        else:
            out_dir = "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE or not 1 <= len(written) <= 160 or not written.strip():
        raise SystemExit("entry.txt failed self-check")


if __name__ == "__main__":
    main()
