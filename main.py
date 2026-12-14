import os

LINE = (
    "My assistant set 14 alarms for my 7 a.m. flight, "
    "then asked at 6:58 if I wanted a summary of sleeping."
)


def main():
    if not LINE.strip() or len(LINE) > 140:
        raise ValueError("entry must be 1 to 140 characters")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
