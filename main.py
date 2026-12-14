import os

LINE = (
    "My pillow got promoted to manager overnight; "
    "quitting on its first morning would ruin my performance review."
)


def main():
    if not 1 <= len(LINE) <= 120:
        raise ValueError("entry line must be 1-120 characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
