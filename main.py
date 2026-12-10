import os

ENTRY = (
    "At 3am, git blame named me as the author of the commit that wiped "
    "production—timestamped three minutes from now—while my unattended "
    "terminal typed the next command."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
