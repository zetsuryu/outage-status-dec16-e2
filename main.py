"""The 3 A.M. Outage Status Page: one calm line.

Writes the status line to /output/entry.txt (falling back to a local
output/ folder when /output is not writable, e.g. a dev machine).
"""

import os

LINE = (
    "3 A.M. outage: our TLS certificate expired at midnight, "
    "pumpkin-style; your data is safe, renewal uploading, "
    "next update 3:15."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    # Gate check: the bounty only judges 1-140 character lines.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE, "status line must be a single line"
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
