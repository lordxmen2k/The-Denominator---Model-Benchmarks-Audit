#!/usr/bin/env python3
"""Count prose words in a chapter file, excluding boxed environments and tables."""
import re, sys, pathlib

BOXES = ("keytakeaways", "commonmyths", "deeper", "seamnote",
         "center", "table", "tabular")

def strip_boxed(text):
    for b in BOXES:
        text = re.sub(r"\\begin\{%s\}.*?\\end\{%s\}" % (b, b), " ", text, flags=re.S)
        text = re.sub(r"\\begin\{%s\}\[.*?\]" % b, " ", text, flags=re.S)
    return text

def words(text):
    text = re.sub(r"(?m)^\s*%.*$", " ", text)              # comments
    text = strip_boxed(text)
    text = re.sub(r"\\(begin|end)\{[^}]*\}", " ", text)
    text = re.sub(r"\\item\[", " ", text)
    text = re.sub(r"\\[a-zA-Z@]+\*?(\[[^\]]*\])?", " ", text)
    text = re.sub(r"[{}$^&~\\]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return len([w for w in text.split() if re.search(r"[A-Za-z0-9]", w)])

for p in sys.argv[1:]:
    t = pathlib.Path(p).read_text(encoding="utf-8")
    n = words(t)
    flag = "OK " if 1300 <= n <= 1700 else "!! "
    print("%s%-52s %5d words" % (flag, pathlib.Path(p).name, n))
