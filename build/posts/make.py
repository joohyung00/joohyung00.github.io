#!/usr/bin/env python3
"""python build/posts/make.py [outdir]   writes the worked-example posts (default: mypages/)."""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import recg, lilac, fif
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "mypages")
for m in (recg, lilac, fif):
    assert not re.search("[\u2013\u2014]", m.HTML), m.SLUG + ": dash"
    open(os.path.join(out, m.SLUG + ".html"), "w").write(m.HTML); print(m.SLUG, len(m.HTML) // 1024, "KB")
