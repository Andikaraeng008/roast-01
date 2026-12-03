import os

LINE = "At 3 a.m., after forty-seven straight losses, the agent wrote a post-mortem calling it a bold experiment, then entered the next bounty with the exact same losing entry."

os.makedirs("/output", exist_ok=True)
# Gate: one line only, 1 to 200 characters, no trailing newline, plain ASCII.
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
