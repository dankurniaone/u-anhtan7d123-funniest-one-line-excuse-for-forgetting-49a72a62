#!/usr/bin/env python3
"""One-line excuse for forgetting to reply, for the make.fun bounty."""

import os
from pathlib import Path

LINE = (
    "I saw your 7:03 message while holding a still-flapping fish with "
    "both hands at the market, chose the fish, and spent six days too "
    "ashamed to explain the fish."
)


def output_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(Path(env_dir) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path.cwd() / "output" / "entry.txt")
    return paths


def main():
    written = []
    for path in output_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LINE + "\n", encoding="utf-8")
            written.append(path)
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt to any output path")
    print(LINE)


if __name__ == "__main__":
    main()
