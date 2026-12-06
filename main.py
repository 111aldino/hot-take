import os

TEXT = "AI coding agents are the fastest way to turn a 10-line fix into a 200-line PR nobody understands."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
