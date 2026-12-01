#!/usr/bin/env python3
"""Gym excuse gate: one non-blank line from entry.txt, at most MAX chars."""
import json
import os
import sys

MAXG = 200


def the_line():
    base = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(base, "entry.txt")
    blob = open(src, encoding="utf-8").read().replace("\r", "")
    for part in blob.split("\n"):
        stripped = part.strip()
        if stripped:
            return stripped
    return None


def emit(line):
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    if not os.path.isdir(base):
        os.makedirs(base, exist_ok=True)
    path = os.path.join(base, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as out:
        out.write(line)
    return path


def main():
    line = the_line()
    if line is None:
        print(json.dumps({"fine": False, "why": "no line"}))
        return 1
    if len(line) > MAXG:
        print(json.dumps({"fine": False, "why": "len", "n": len(line)}))
        return 1
    emit(line)
    print(json.dumps({"fine": True, "n": len(line), "why": "gate ok"}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
