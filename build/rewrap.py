#!/usr/bin/env python3
"""
Re-wrap over-long source lines.

The list-label repair flattens an item's body onto one line so that it
can be handled as a single string. That is valid LaTeX but it makes the
source unreadable, and this repository is published for others to read.

This pass breaks a long line back into lines of about 78 characters,
but only at spaces that are outside braces, outside brackets and
outside mathematics, so that no command, no optional argument and no
equation is split. Lines that look like table rows are left alone.

Usage: python3 build/rewrap.py [file ...]
"""
import glob
import re
import sys

WIDTH = 78
SKIP = re.compile(r"&|\\\\$|\\begin\{tabular\}|\\end\{tabular\}|\\caption\{"
                  r"|\\item\[|\\label\{|\\includegraphics")


def breakable_positions(line):
    """Indices of the spaces at which the line may be broken."""
    out = []
    brace = 0
    bracket = 0
    math = False
    i = 0
    n = len(line)
    while i < n:
        two = line[i:i + 2]
        if two in (r"\[", r"\]"):
            i += 2
            continue
        c = line[i]
        if c == "$":
            math = not math
        elif c == "{":
            brace += 1
        elif c == "}":
            brace -= 1
        elif c == "[":
            bracket += 1
        elif c == "]":
            bracket -= 1
        elif c == " " and brace == 0 and bracket == 0 and not math:
            # do not break inside a command name such as \emph
            if i > 0 and line[i - 1] == "\\" and \
                    re.match(r"\\[A-Za-z]+$", line[:i]):
                pass
            else:
                out.append(i)
        i += 1
    return out


def rewrap_line(line, width):
    if len(line) <= width or SKIP.search(line):
        return [line]
    parts = []
    rest = line
    while len(rest) > width:
        pos = breakable_positions(rest)
        cut = None
        for p in pos:
            if p > width * 0.55:
                cut = p
                break
        if cut is None:
            if pos:
                cut = pos[-1]
            else:
                break
        parts.append(rest[:cut].rstrip())
        rest = rest[cut:].lstrip()
    parts.append(rest)
    return parts


def rewrap_file(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    out = []
    changed = False
    for line in lines:
        new = rewrap_line(line, WIDTH)
        if len(new) > 1:
            changed = True
        out.extend(new)
    if changed:
        open(path, "w", encoding="utf-8").write("\n".join(out))
    return changed


def main():
    files = sys.argv[1:]
    if not files:
        files = sorted(glob.glob("source/chapters/*.tex")) + \
            ["source/frontmatter.tex", "source/backmatter.tex"]
    for f in files:
        if rewrap_file(f):
            print("%-32s rewrapped" % f)


if __name__ == "__main__":
    main()
