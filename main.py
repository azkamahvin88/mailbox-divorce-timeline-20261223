"""Write the single entry line to /output/entry.txt."""
import os

LINE = "Sorry I'm late — my neighbor asked a 'quick question' at the mailbox and I now know his entire divorce timeline."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
