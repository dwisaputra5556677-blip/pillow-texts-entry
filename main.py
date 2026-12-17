import os

ENTRY = "We need to talk: you drooled, stole the cold side twice, and still blame me for your dreams."


def validate(entry):
    assert 1 <= len(entry) <= 140, "entry must be 1-140 characters"
    assert entry.endswith("."), "entry must finish with a period"
    assert "\n" not in entry, "entry must be one line"
    assert "http" not in entry.lower() and "www." not in entry.lower(), "no links"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"chars={len(ENTRY)}")


if __name__ == "__main__":
    main()
