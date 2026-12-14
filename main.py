import os

ENTRY = "I set 14 alarms, then dreamed I was turning them off in the settings menu; even asleep, I was thorough."

assert 1 <= len(ENTRY) <= 120
assert "\n" not in ENTRY

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
