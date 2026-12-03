"""Planet Earth v2.0 Patch Notes — one-line entry writer.

Writes the single patch-notes line to entry.txt inside MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = "v2.0: Fixed gravity after 4.5 billion years of uptime. Users who jumped in 2025 will land in 2026. No rollback planned."
# 119 chars — inside the 1-180 gate, one line, no trailing spaces.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
