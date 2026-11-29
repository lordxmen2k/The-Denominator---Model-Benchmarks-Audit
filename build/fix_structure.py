#!/usr/bin/env python3
"""
Repair the structural LaTeX defects in the book's source.

  1. A section, subsection or chapter title whose closing brace is
     missing gets one appended, and the title is kept on one source
     line.
  2. A mythbox or description item whose label is a \\textbf{...} group
     is rebuilt in the house form: the label alone inside the brackets
     on one source line, with the body text below it.
  3. A stray closing brace immediately after the label, or left inside
     the optional argument, is removed.

Usage: python3 build/fix_structure.py [file ...]
"""
import glob
import re
import sys

TITLE_RE = re.compile(r"\\(section|subsection|subsubsection|chapter)\{")
ITEM_RE = re.compile(r"\\item\[")
TEXTBF = "\\textbf{"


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
        elif c == "]" and depth == 0:
            # LaTeX ends an \item argument at the first closing bracket
            # at brace depth zero; a nested '[' does not open a level.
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


def fix_titles(text):
    """Flatten a title whose closing brace is on a later line, and close a
    title whose closing brace is missing altogether."""
    out = text
    pos = 0
    while True:
        m = TITLE_RE.search(out, pos)
        if m is None:
            return out
        ob = m.end() - 1          # the '{' of the title
        te = match_brace(out, ob)
        if te == -1:
            # no closing brace anywhere: close it on this line
            nl = out.find("\n", m.start())
            if nl == -1:
                nl = len(out)
            out = out[:nl] + "}" + out[nl:]
            pos = nl + 1
            continue
        if "\n" in out[m.end():te]:
            flat = re.sub(r"\s*\n\s*", " ", out[m.end():te]).strip()
            rep = out[m.start():m.end() - 1] + "{" + flat + "}"
            out = out[:m.start()] + rep + out[te + 1:]
            pos = m.start() + len(rep)
            continue
        pos = te + 1


def fix_items(text):
    out = text
    pos = 0
    changed = 0
    while True:
        m = ITEM_RE.search(out, pos)
        if m is None:
            break
        ob = m.end()
        cb = match_bracket(out, ob)
        if cb < 0:
            pos = ob
            continue
        content = out[ob:cb]
        after = out[cb + 1:]
        tb = out.find(TEXTBF, ob)
        if tb != -1 and tb < cb:
            te = match_brace(out, tb + len(TEXTBF))
            if te != -1:
                label = out[tb - len(TEXTBF):te + 1]
                body = out[te + 1:cb].strip()
                if body.startswith("}"):
                    body = body[1:].strip()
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
                # continue from just after the label, so that any item
                # nested inside the body is itself repaired
                pos = m.start() + len("\\item[" + label + "]")
                continue
        flat = re.sub(r"\s*\n\s*", " ", content).strip()
        tail = after
        if tail.startswith("}"):
            tail = tail[1:]
        rep = "\\item[" + flat + "]" + tail
        out = out[:m.start()] + rep
        changed += 1
        pos = m.start() + len(rep)
    return out, changed


def main():
    files = sys.argv[1:]
    if not files:
        files = sorted(glob.glob("source/chapters/*.tex")) + \
            ["source/frontmatter.tex", "source/backmatter.tex"]
    for f in files:
        original = open(f, encoding="utf-8").read()
        s = fix_titles(original)
        s, n = fix_items(s)
        if s != original:
            open(f, "w", encoding="utf-8").write(s)
            print("%-30s %d items rebuilt" % (f, n))


if __name__ == "__main__":
    main()
