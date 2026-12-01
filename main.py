import os

# One funny line: privacy, as interpreted by a smart speaker.
LINE = "I asked my smart speaker for privacy, so now it only listens when I'm asleep."

def main():
    text = LINE.strip()
    if not text or len(text) > 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
