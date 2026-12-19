import os

# Three words carry the alert; the parenthesis lands the twist.
# "Fiction" turns a backup failure into a story that never held up.
# "Plot holes" makes the restore, not the outage, deliver the punchline.
ENTRY = "Backup Was Fiction (restore discovered the plot holes)"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
