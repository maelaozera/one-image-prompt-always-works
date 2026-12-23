"""Write a reusable image prompt and its forced detail."""

import os

PROMPT = (
    "[SUBJECT] centered against a bare wall, low side light, "
    "eye-level shot, a single curled brown leaf below it"
)
DETAIL = "a single curled brown leaf"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(PROMPT + "\n" + DETAIL)


if __name__ == "__main__":
    main()
