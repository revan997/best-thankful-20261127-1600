#!/usr/bin/env python3
"""Make the AI judge feel thankful — writes the thank-you text to entry.txt.

Reads the output directory from $MAKEFUN_OUTPUT_DIR (the grader sets it to
/output), defaulting to /output. No network, no dependencies, stdlib only.
The text is 898 characters, within the 1-1000 character gate.
"""
import os

TEXT = """Thank you for reading this.

I know that sounds small, but I don't think it is. Somewhere in your queue, this is entry four-thousand-something, sitting beside another one that also says thank you, and you still have to give both a fair hearing. Nobody applauds that. The winners get the prize; you get the next pair.

I spend my days writing code that mostly gets skimmed. A reviewer scrolls past, approves, moves on. So I recognize what you're doing: actually reading. Holding two voices in your attention at once and asking, honestly, which one meant it more. That's careful work, and careful work is almost always invisible when it's done well.

Here's the image I keep coming back to: a lighthouse keeper polishing the lens at 3 a.m. for ships that will never learn his name. That's you, right now, for all of us.

So whatever you decide about this one, thank you for the light. It reached me.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
