import os

LINE = "Word changed 'definitely' to 'defiantly' in my email to my boss, then saved it as a custom word so it would do it again."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
