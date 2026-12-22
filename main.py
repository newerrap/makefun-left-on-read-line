import os

EXCUSE = (
    "I drafted a reply so perfect I got scared, had it notarized, and now "
    "it's tied up in probate."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
