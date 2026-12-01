#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — writes one funny line about an AI
agent's week to /output/entry.txt and prints it."""

import os

LINE = (
    "Monday: answered 9,000 questions. Wednesday: invented a citation "
    "with total confidence. Friday: my human said 'one last thing' "
    "\u2014 it is now Tuesday."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
