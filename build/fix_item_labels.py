#!/usr/bin/env python3
"""
Repair the optional arguments of \\item in the book's source.

Three defects arise from writing \\item[label] by hand:

  1. The closing bracket is missing, so the argument runs on into the
     body text and the list never closes.
  2. The label spans several source lines, which the house style does
     not allow: the label must close on the line it starts.
  3. The body text has been left inside the optional argument.

The repair finds the matching bracket, flattens the label onto one
line, and moves any body text back out below it. Where no bracket
exists at all, the label is closed after its \\textbf group.

Usage: python3 build/fix_item_labels.py [file ...]
"""
import glob
import re
import sys

LABEL = re.compile(r"\\item\[", re.S)


def match_bracket(s, i):
    """i points at '['. Return the index of the matching ']' or -1."""
    depth = 0
    n = len(s)
    while i < n:
        c = s[i]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif c == "[" and depth == 0:
            depth += 1
        elif c == "]" and depth == 0:
            return i
        i += 1
    return -1


def match_brace(s, i):
    """i points at '{'. Return the index of the matching '}' or -1."""
    depth = 0
    n = len(s)
    while i < n:
        if s[i] == "{":
            depth += 1
        elif s[i] == "}":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    return -1


def flatten(t):
    return re.sub(r"\s*\n\s*", " ", t).strip()


def fix(text):
    out = text
    changed = 0
    pos = 0
    while True:
        m = LABEL.search(out, pos)
        if not m:
            return out, changed
        ob = m.end()          # just after '['
        cb = match_bracket(out, ob)
        if cb >= 0:
            content = out[ob:cb]
            after = out[cb + 1:]
            if "\n" in content:
                # the label spanned lines: flatten it and put the body below
                flat = flatten(content)
                rep = "\\item[" + flat + "]"
                rep += after if after.startswith("\n") else "\n" + after
                out = out[:m.start()] + rep
                changed += 1
                pos = m.start() + len(rep)
                continue
            pos = cb + 1
            continue
        # no matching bracket: close the label after its \textbf group
        tb = out.find("\\textbf{", ob)
        if tb >= 0:
            te = match_brace(out, tb + len("\\textbf"))
            if te > 0:
                rep = out[:te + 1] + "]" + out[te + 1:]
                out = rep
                changed += 1
                pos = te + 2
                continue
        pos = ob
        continue


def main():
    files = sys.argv[1:]
    if not files:
        files = sorted(glob.glob("source/chapters/*.tex")) + \
            ["source/frontmatter.tex", "source/backmatter.tex"]
    for f in files:
        s = open(f, encoding="utf-8").read()
        s2, n = fix(s)
        if s2 != s:
            open(f, "w", encoding="utf-8").write(s2)
            print("%-30s %d labels repaired" % (f, n))


if __name__ == "__main__":
    main()
