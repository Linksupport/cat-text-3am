import os

LINE = "you left the bathroom door open last night. decisions were made in there. we don't need to talk about it."


def main():
    assert len(LINE) <= 120
    target_dir = "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
        path = os.path.join(target_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        target_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(target_dir, exist_ok=True)
        path = os.path.join(target_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    print("chars:", len(LINE))


if __name__ == "__main__":
    main()
