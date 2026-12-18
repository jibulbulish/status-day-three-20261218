# SPDX-License-Identifier: MIT
"""Funniest one-line status update from an agent stuck on day three.

Round one's roadmap-and-standup line scored below half, so this
rebuild gives the bug a biography instead: a name, a family and
voting rights, while the agent's authority quietly declines. The
contrast is the joke, it is deadpan rather than zany, and it reads
like a real status update that has stopped pretending.
"""
import os
import pathlib

LINE = (
    "Day three update: the bug now has a name, a family and voting "
    "rights, and I have this status report and declining authority."
)


def main() -> None:
    assert len(LINE) <= 280, len(LINE)
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
