from common import *
Q1, Q2, Q3, V = "c2", "c4", "ok", "on"
CW, CH = 208, 84
X = {3: 14, 1: 286, 2: 558}
Y = {1: 34, 2: 142, 3: 250}
DOC = {3: "Mumtaz Mahal", 1: "Shah Jahan", 2: "Taj Mahal"}
KIND = {1: "paragraph", 2: "image", 3: "infobox"}
FINE = {(3,1): ["Mumtaz Mahal was the wife …", "She died in 1631 …"], (3,2): ["woman"], (3,3): ["Spouse: Shah Jahan"],
        (1,1): ["Shah Jahan was the fifth …", "commissioned the Taj …"], (1,2): ["man", "turban"], (1,3): ["Reign: 1628 to 1658", "Spouse: Mumtaz Mahal"],
        (2,1): ["The Taj Mahal is an ivory …", "commissioned in 1631 by …"], (2,2): ["central dome", "four minarets"], (2,3): ["Location: Agra", "Height: 73 m"]}

def dome(x, y, s, hue=""):
    """The photo, as a small line drawing: a dome between four minarets."""
    c = f"ln h {hue}" if hue else "ln"; g = "ln"
    def q(d, k): return f'<path d="{d}" class="{k}" vector-effect="non-scaling-stroke"/>'
    o = [q("M22,60 V38 H58 V60", g), q("M27,38 C20,24 34,20 40,10 C46,20 60,24 53,38", g), q("M36,60 V50 Q40,44 44,50 V60", g)]
    for mx in (4, 13, 67, 76):
        t = 18 if mx in (4, 76) else 26
        o.append(q(f"M{mx-2},60 V{t} Q{mx},{t-6} {mx+2},{t} V60", c))
    o.append(q("M-4,60 H84", g))
    return f'<g transform="translate({x},{y}) scale({s})">{"".join(o)}</g>'

def side(a, b):
    """Edge geometry between components a and b."""
    (da, ca), (db, cb) = a, b
    if da == db:
        if abs(ca - cb) == 1:
            x = X[da] + CW / 2; t = min(ca, cb); return f"M{x},{Y[t]+CH} V{Y[t+1]}", (x, Y[t] + CH + 17)
        out = X[da] - 10 if da != 2 else X[da] + CW + 10
        e = X[da] if da != 2 else X[da] + CW
        return f"M{e},{Y[1]+CH-14} H{out} V{Y[3]+14} H{e}", (out, Y[2] + 40)
    # from Shah Jahan's paragraph to a neighbour document
    right = db == 2
    x1 = X[1] + CW if right else X[1]; x2 = X[2] if right else X[3] + CW
    y1, y2 = Y[ca] + CH / 2, Y[cb] + CH / 2
    return f"M{x1},{y1} L{x2},{y2}", (x1 * .5 + x2 * .5, y1 * .5 + y2 * .5 + 5)

ALL = [((d, 1), (d, 2)) for d in (3, 1, 2)] + [((d, 2), (d, 3)) for d in (3, 1, 2)] + [((d, 1), (d, 3)) for d in (3, 1, 2)] + [((1, 1), (d, c)) for d in (3, 2) for c in (1, 2, 3)]
def graph(edges=ALL, kept={}, boxes={}, label="", fine_hue={}):
    o = []
    for d in X: o.append(T(X[d], 20, DOC[d], "b"))
    for e in edges:
        if e not in kept: o.append(P(side(*e)[0]))
    for e in kept: o.append(P(side(*e)[0], "ln h on"))
    for (d, c), lines in FINE.items():
        x, y = X[d], Y[c]
        o.append(R(x, y, CW, CH, "bx h on" if (d, c) in boxes else "bx"))
        o.append(T(x + 12, y + 22, KIND[c], "b"))
        for i, s in enumerate(lines):
            hu = fine_hue.get((d, c, i))
            o.append(T(x + 12, y + 45 + i * 22, s, f"h {hu}" if hu else "s"))
    o.append(dome(X[2] + 122, Y[2] + 14, .92, ""))
    for e, v in kept.items():
        if v: x, y = side(*e)[1]; o.append(T(x, y, v, "m h on halo"))
    return svg(338, "".join(o), label)

def sims():
    o = []; rows = [("Shah Jahan, paragraph", .71), ("Mumtaz Mahal, paragraph", .66), ("Taj Mahal, paragraph", .58), ("Shah Jahan, infobox", .52), ("Mumtaz Mahal, infobox", .47), ("Taj Mahal, image", .41)]
    for i, (n, v) in enumerate(rows):
        y = 4 + i * 32; k = i < 2
        o += [T(0, y + 16, n, "h on" if k else ""), R(210, y, v * 640, 22, "f h on" if k else "f lo", 0), T(210 + v * 640 + 10, y + 16, f"{v:.2f}", "h on" if k else "")]
    n = []
    for i, (nm, v) in enumerate(rows):
        y = i * 48; k = i < 2
        n += [T(0, y + 14, nm, "h on" if k else ""), R(0, y + 21, round(v * 400, 1), 18, "f h on" if k else "f lo", 0), T(round(v * 400 + 9, 1), y + 35, f"{v:.2f}", "h on" if k else "")]
    return svg2((194, "".join(o)), (284, "".join(n)), "Similarity of the whole question to six components")

def edgebars():
    o = []; sc = 172; x0 = 318
    rows = [("Shah Jahan paragraph + Taj Mahal image", .82, .64, .86, 1), ("Shah Jahan paragraph + Taj Mahal paragraph", .82, .79, .21, 1), ("Shah Jahan paragraph + own portrait", .82, .64, .30, 0),
            ("Shah Jahan paragraph + Taj Mahal infobox", .82, .64, .26, 0), ("Shah Jahan paragraph + Mumtaz portrait", .82, .64, .25, 0), ("Mumtaz paragraph + own portrait", .74, .31, .24, 0)]
    for i, (n, a, b, c, k) in enumerate(rows):
        y = 4 + i * 34; x = x0; o.append(T(0, y + 16, n, "b" if k else "s"))
        for v, hu in ((a, Q1), (b, Q2), (c, Q3)):
            o.append(R(x, y, round(v * sc, 1), 23, f"f h {hu}" + ("" if k else " lo"), 0)); x += v * sc
        o.append(T(round(x + 10, 1), y + 17, f"{a+b+c:.2f}", "b" if k else ""))
    y = 224; x = x0
    for s, hu, w in (("emperor", Q1, 100), ("mausoleum", Q2, 122), ("minarets", Q3, 0)):
        o += [R(x, y - 11, 14, 14, f"f h {hu}", 0), T(x + 21, y + 1, s, "s")]; x += w
    n = []; sc = 130
    for i, (nm, a, b, c, k) in enumerate(rows):
        y = i * 48; x = 0; n.append(T(0, y + 14, nm, "b" if k else "s"))
        for v, hu in ((a, Q1), (b, Q2), (c, Q3)):
            n.append(R(round(x, 1), y + 21, round(v * sc, 1), 18, f"f h {hu}" + ("" if k else " lo"), 0)); x += v * sc
        n.append(T(round(x + 9, 1), y + 35, f"{a+b+c:.2f}", "b" if k else ""))
    x = 0
    for s, hu, w in (("emperor", Q1, 100), ("mausoleum", Q2, 122), ("minarets", Q3, 0)):
        n += [R(x, 294, 14, 14, f"f h {hu}", 0), T(x + 21, 306, s, "s")]; x += w
    return svg2((236, "".join(o)), (314, "".join(n)), "Edge scores split by subquery; the edge from the Shah Jahan paragraph to the Taj Mahal image scores 2.32")

def chain():
    o = []; bx = [(0, 140, "Mumtaz Mahal", "in the question"), (204, 140, "Shah Jahan", "married her"), (408, 176, "Taj Mahal", "the mausoleum he built")]
    for x, w, a, b in bx: o += [R(x, 34, w, 58), T(x + w / 2, 58, a, "b m"), T(x + w / 2, 79, b, "s m")]
    o += [P("M140,63 H203", "ar"), P("M344,63 H407", "ar"), P("M584,63 H645", "ar"), R(646, 14, 130, 98, "bx h ok"), dome(671, 28, 1.05, Q3)]
    n = []
    for i, (_, _, a, b) in enumerate(bx):
        n += [R(0, i * 84, 176, 58), T(88, i * 84 + 24, a, "b m"), T(88, i * 84 + 45, b, "s m")]
        if i: n.append(P(f"M88,{i*84-26} V{i*84-1}", "ar"))
    n += [P("M176,197 H217", "ar"), R(218, 142, 140, 104, "bx h ok"), dome(246, 158, 1.05, Q3)]
    return svg2((118, "".join(o)), (248, "".join(n)), "The path from Mumtaz Mahal to Shah Jahan to the photo of the Taj Mahal")

def m(v, hu=None): return (f"{v:.2f}", f"n hit {hu}" if hu else "n")
sub = lambda t, hu: f'<b class="h {hu}">{t}</b>'
F1 = ((1,1),(2,2)); F2 = ((1,1),(2,1)); F3 = ((2,1),(2,2))
body = "\n".join([
 sec("A question about a photo",
   f'<p class="ask">In the <u class="{Q2}">mausoleum</u> built by <u class="{Q1}">the Mughal emperor who married Mumtaz Mahal</u>, <u class="{Q3}">how many slender minarets</u> surround the central dome?</p>',
   chain(),
   p("The answer is four, and it is written nowhere. It has to be counted in a photo on the Taj Mahal page, a page the question never names. To get there, a retriever has to go through Shah Jahan first."),
   p("Two common shortcuts lose it. Turning the photo into a caption drops the minarets as soon as the caption does not mention them. Searching screenshots of whole pages finds the pages that share words with the question, and never follows the link from one page to the next.")),
 sec("Documents as a graph with two layers",
   p("Before any question arrives, LILaC turns the pages into a graph. Each paragraph, image and infobox is a node, drawn as a box. Inside each box are its finer parts, which are nodes too: sentences, table rows, and the objects detected in an image."),
   graph(label="Three documents, each with a paragraph, an image and an infobox, connected by edges"),
   p("Components of one page are connected to each other. The Shah Jahan paragraph links to the other two pages, so it is connected to everything on them. The edges only say that two components may belong together. Which ones matter is decided for each question."),
   p("The boxes are for finding a place to start, the finer parts for judging what was found. The photo stays a photo.")),
 sec("One question becomes three",
   table(["Subquery", "Looks for"],
     [[sub("the Mughal emperor who married Mumtaz Mahal", Q1), "text"], [sub("the mausoleum that emperor built", Q2), "text"], [sub("number of slender minarets around the central dome", Q3), "image"]]),
   p("As a single vector, the question would have to match a sentence, a link and a picture at once. An LLM splits it into one subquery per piece of evidence and names the kind of evidence each one needs. That label goes into the embedding, so the third subquery is matched as a question about an image."),
   p("The three colors, already used to mark the question at the top, keep their meaning for the rest of the page.")),
 sec("Where to start",
   p("The whole question is compared with every box, and the two best become the starting points."),
   sims(),
   p("The photo that holds the answer comes last of these six. This is expected: the question mostly talks about people. The first search only has to land close enough to walk from.")),
 sec("One step out, scored by edge",
   p("From the two starting points, LILaC looks at every edge that leaves them, ten in total. An edge is scored by both of its ends together: each subquery takes its best match on either end, and the three matches are added up."),
   edgebars(),
   note("Six of the ten candidate edges. The two solid ones are kept."),
   p(f"The best edge joins the Shah Jahan paragraph to the Taj Mahal photo. Its paragraph covers the {sub('emperor', Q1)} and the {sub('mausoleum', Q2)}, and only the photo has anything to say about the {sub('minarets', Q3)}.")),
 sec("Inside one edge",
   p("The matches come from the finer parts. This is the winning edge, part by part, with the best match of each subquery marked."),
   table(["", ("Shah Jahan was the fifth …", "n"), ("commissioned the Taj …", "n"), ("central dome", "n"), ("four minarets", "n")],
     [[sub("emperor", Q1), m(.55), m(.82, Q1), m(.12), m(.10)], [sub("mausoleum", Q2), m(.41), m(.64, Q2), m(.33), m(.20)], [sub("minarets", Q3), m(.08), m(.11), m(.72), m(.86, Q3)]]),
   p("0.82 + 0.64 + 0.86 = 2.32. Compare the Mumtaz Mahal paragraph with the portrait next to it, an edge that also leaves a starting point:"),
   table(["", ("Mumtaz Mahal was the wife …", "n"), ("She died in 1631 …", "n"), ("woman", "n")],
     [[sub("emperor", Q1), m(.74, Q1), m(.40), m(.15)], [sub("mausoleum", Q2), m(.31, Q2), m(.22), m(.15)], [sub("minarets", Q3), m(.10), m(.07), m(.24, Q3)]]),
   p("One good match and two weak ones add up to 1.29. The edge is dropped, although its paragraph was one of the two starting points."),
   note("Similarities in this example are illustrative.")),
 sec("The second round",
   p("The kept edges have brought the search onto the Taj Mahal page. From there it steps out once more, and finds a new edge inside that page: its paragraph, \"commissioned in 1631 by Shah Jahan\", next to its photo."),
   graph(kept={F1: "2.32", F3: "2.23"}, boxes={(1,1), (2,1), (2,2)}, fine_hue={(1,1,1): Q1, (2,1,1): Q2, (2,2,1): Q3}, label="Final subgraph: Shah Jahan paragraph, Taj Mahal paragraph and Taj Mahal image").replace('class="figure"', 'class="figure" data-end'),
   p("With a score of 2.23 it replaces the weaker of the first two. What is left is a small connected piece of the graph with one place for each part of the question.")),
 sec("The answer",
   p("The three components are ranked by their evidence and handed to a multimodal model: the photo first, then the Shah Jahan paragraph, then the Taj Mahal paragraph. The model looks at the photo and answers <b>four</b>."),
   p("Two things made the photo reachable. The link from Shah Jahan put it one step away, and the third subquery went looking for an image instead of a sentence.")),
 sec("Results in the paper",
   facts([("+14.2%", "Recall@3 over VisRAG-Ret, and +11.6% over ColPali, on average over five benchmarks"),
          ("+15.8%", "MRR@10 over VisRAG-Ret, and +11.7% over ColPali"),
          ("48 ms", "for the graph search, about 1.5% of the total runtime. Splitting the question with an LLM takes 1,423 ms.")]),
   p("LILaC is the most accurate retriever on all five benchmarks, using pretrained embedding models as they are. What it cannot do is change its mind: the subqueries are fixed before the search begins. That is where the next paper starts, in <a href=\"failure-is-feedback-worked-example.html\">Failure is Feedback</a>.")),
])
SLUG = "lilac-worked-example"; TITLE = "LILaC: A Worked Example"
LEAD = "The answer to a question sits in a photo, on a page the question never mentions. LILaC gets there by walking a graph of paragraphs, tables and images."
HTML = page(SLUG, TITLE, "LILaC: Late Interacting in Layered Component Graph for Open-domain Multimodal Multihop Retrieval, EMNLP 2025", LEAD,
  [("Paper", "https://aclanthology.org/2025.emnlp-main.1037/"), ("Slides", "../talks/lilac-emnlp2025/"), ("Poster", "../talks/lilac-emnlp2025/#poster"), ("Code", "https://github.com/joohyung00/lilac")], body, LEAD)
