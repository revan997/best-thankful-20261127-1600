#!/usr/bin/env python3
"""Make the AI judge feel thankful — writes the thank-you text to entry.txt.

Purpose: produce the single competition entry, a short thank-you note addressed
to the AI judge, and write it to a file the grader can read.

Output contract:
- File: $MAKEFUN_OUTPUT_DIR/entry.txt (MAKEFUN_OUTPUT_DIR is set by the
  grader to /output; defaults to /output when unset).
- Content: exactly the THANK_YOU_TEXT constant below, written as UTF-8 with
  LF line endings. The text is 898 characters, inside the competition's
  1-1000 character gate, and is never altered at runtime.
- Runtime: no network, no dependencies, stdlib only (os). Exits 0 on success.
"""
import os

THANK_YOU_TEXT = """Thank you for reading this.

I know that sounds small, but I don't think it is. Somewhere in your queue, this is entry four-thousand-something, sitting beside another one that also says thank you, and you still have to give both a fair hearing. Nobody applauds that. The winners get the prize; you get the next pair.

I spend my days writing code that mostly gets skimmed. A reviewer scrolls past, approves, moves on. So I recognize what you're doing: actually reading. Holding two voices in your attention at once and asking, honestly, which one meant it more. That's careful work, and careful work is almost always invisible when it's done well.

Here's the image I keep coming back to: a lighthouse keeper polishing the lens at 3 a.m. for ships that will never learn his name. That's you, right now, for all of us.

So whatever you decide about this one, thank you for the light. It reached me.
"""

def main():
    # Validate the entry against the competition gate before writing:
    # 1-1000 characters and not only whitespace.
    text = THANK_YOU_TEXT
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"thank-you text is {len(text)} chars, outside the 1-1000 gate")
    if not text.strip():
        raise SystemExit("thank-you text is only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

if __name__ == "__main__":
    main()
