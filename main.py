"""Fastest Distinct Word Counter: distinct words on every line.

Reads a UTF-8 document from /input/<id>.in (MAKEFUN_INPUT_DIR /
MAKEFUN_OUTPUT_DIR honoured; stdin/stdout when there is no input
file) and writes one integer per line to /output/<id>.out: how many
distinct words that line holds. A word is a maximal run of characters
other than spaces and tabs; words compare exactly (case and accents
count), and CRLF line endings are handled.

Method: read the whole file as bytes once, split at LF, and count
len(set(line.split())) per line. Working on bytes keeps UTF-8 words
exact (identical bytes are identical words) and lets the C splitter
and set do the work. Documents of mostly short lines (a few words
each) take a second path that answers 0-3 word lines by direct
comparison instead of building a set.
"""

import os
import sys


def solve(data):
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        lines.pop()
    if len(data) // max(len(lines), 1) < 24:
        # Mostly short lines: avoid a set for 0-3 words.
        out = []
        append = out.append
        for line in lines:
            words = line.split()
            count = len(words)
            if count < 2:
                append(str(count))
            elif count == 2:
                append("1" if words[0] == words[1] else "2")
            elif count == 3:
                append(
                    str(
                        1
                        + (words[1] != words[0])
                        + (words[2] != words[0] and words[2] != words[1])
                    )
                )
            else:
                append(str(len(set(words))))
    else:
        out = [str(len(set(line.split()))) for line in lines]
    return ("\n".join(out) + "\n").encode()


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(input_dir):
        names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    if names:
        name = sorted(names)[0]
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as handle:
            handle.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
