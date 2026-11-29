#!/usr/bin/env python3
"""
Repair the structural LaTeX defects in the book's source.

  1. A section, subsection or chapter title whose closing brace is
     missing gets one appended, and the title is kept on one source
     line.
  2. A mythbox or description item whose label is a \\textbf{...} group
     is rebuilt in the house form: the label alone inside the brackets
     on one source line, with the body text below it.
  3. A stray closing brace immediately after an item's bracket is
     removed.

Usage: python3 build/fix_structure.py [file ...]
"""
import glob
import re
import sys

TITLE = re.compile(r"\\(section|subsection|chapter|subsubsection)\{")
ITEM = re.compile(r"\\item\[")


def match_bracket(s, i):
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


def fix_titles(text):
    """A title command with no closing brace on its line gets one."""
    out = []
    for line in text.split("\n"):
        m = TITLE.search(line)
        if m:
            seg = line[m.end() - 1:]
            opens = len(re.findall(r"(?<!\\)\{", seg))
            closes = len(re.findall(r"(?<!\\)\}", seg))
            if opens > closes:
                line = line + "}"
        out.append(line)
    return "\n".join(out)


def fix_items(text):
    """Rebuild \\item[label] in the house form."""
    out = text
    pos = 0
    changed = 0
    while True:
        m = ITEM.search(out, pos)
        if not m:
            return out, changed
        ob = m.end()
        cb = match_bracket(out, ob)
        if cb < 0:
            pos = ob
            continue
        content = out[ob:cb]
        after = out[cb + 1:]
        tb = out.find("\\textbf{", ob)
        if tb >= 0 and tb < cb:
            te = match_brace(out, tb + len("\\textbf"))
            if te > 0:
                label = out[tb - len("\\textbf"):te + 1]
                body = out[te + 1:cb].strip()
                tail = after
                if tail.startswith("}"):
                    tail = tail[1:]
                tail = tail.lstrip("\n")
                rep = "\\item[" + label + "]"
                if body:
                    rep += "\n" + body
                if tail:
                    rep += "\n" + tail
                out = out[:m.start()] + rep
                changed += 1
                pos = m.start() + len(rep)
                continue
        # no \textbf label: flatten the label onto one line
        flat = re.sub(r"\s*\n\s*", " ", content).strip()
        rep = "\\item[" + flat + "]"
        if after.startswith("}"):
            after = after[1:]
        out = out[:m.start()] + rep + after
        changed += 1
        pos = m.start() + len(rep)


def main():
    files = sys.argv[1:]
    if not files:
        files = sorted(glob.glob("source/chapters/*.tex")) + \
            ["source/frontmatter.tex", "source/backmatter.tex"]
    for f in files:
        s = open(f, encoding="utf-8").read()
        s = fix_titles(s)
        s, n = fix_items(s)
        if s != open(f, encoding="utf-8").read():
            open(f, "w", encoding="utf-8").write(s)
            print("%-30s %d items rebuilt" % (f, n))


if __name__ == "__main__":
    main()
