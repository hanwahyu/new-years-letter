#!/usr/bin/env python3
"""Write the New Year letter to /output/entry.txt (deterministic)."""
import os

LETTER = """Dear Mrs. Hartono,

Happy New Year. I am not very good at writing letters, so I will just write this one plainly.

In October, when I got my essay back, you had written in the margin: 'You already know how to say this — just say it plainly.' I had spent a whole night trying to make it sound clever. After that I rewrote it in half an hour, and it was the first essay I was not embarrassed to read out loud.

Thank you for not just marking what was wrong, but for showing me what to do instead. I hope next year I can write like that the first time, without needing a whole night first.

Happy New Year, Mrs. Hartono. I hope your year is as steady and kind as your classes are.

— Rafi
"""

def main():
    text = LETTER
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"letter is {len(text)} chars, must be 1-1000")
    if not text.strip():
        raise SystemExit("letter is only whitespace")
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("written entry differs from the letter")

if __name__ == "__main__":
    main()
