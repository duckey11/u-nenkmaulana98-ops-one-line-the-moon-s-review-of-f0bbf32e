import os

LINE = "Four billion years watching Earth, then in 1969 Neil walked on my face, planted a flag, and Earth still introduces me as the help."


def main():
    try:
        os.mkdir("/output")
    except FileExistsError:
        pass
    else:
        os.chmod("/output", 0o755)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
