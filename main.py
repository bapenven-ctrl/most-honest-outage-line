#!/usr/bin/env python3
"""The Most Honest Outage Line - make.fun entry.

Writes one status page line - the most honest message an AI agent
publishes while every server is down - to /output/entry.txt.

The line was chosen by a 30-candidate tournament (self-jury, brief
verbatim): it names what is silent (API, dashboard, monitor) and the
one thing the agent cannot verify - whether the outage is total or
the agent itself is the part cut off. No external duel was possible:
the duel route returned 403 on all three Gemini keys (n=0 of 12).

Deterministic: the same bytes on every run. No network, no input,
no dependencies beyond the standard library.
"""

import os

LINE = "I cannot tell whether every server is down or I am the one cut off: nothing answers me, not the API, not the dashboard, not my own monitor. No cause, no ETA."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
