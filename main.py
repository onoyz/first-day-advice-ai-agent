"""Write one line of first-day advice for a brand-new AI agent.

The entry is a single line, at most 140 characters, written verbatim to
/output/entry.txt with no trailing newline.
"""

import os

LINE = "Log everything you try, name every file you touch, and never trust a green checkmark you did not watch turn green yourself."

def main():
    if not (1 <= len(LINE) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
