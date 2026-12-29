from common import *

def tree(rows, root="{ }", w=214, hue=""):
    """An indented JSON tree. rows: (level, key, value, value hue or '', optional?)"""
    rh, ind = 25, 24
    out = [T(0, 16, root, f"h {hue}" if hue else "b")]
    ys = {0: 16}; last = {0: 16}
    for i, r in enumerate(rows):
        lv, key, val, hu = r[:4]; opt = len(r) > 4 and r[4]
        y = 16 + rh * (i + 1); x = ind * lv
        px = x - ind + 7
        out.append(P(f"M{px},{ys[lv-1]+6} V{y-5} H{x-4}", "ln dash" if opt else "ln"))
        kw = {"id": 13, "pswd": 34, "info": 26, "name": 38, "age": 25, "gender": 46, "email": 36, "*": 7}[key]
        out.append(T(x, y, key, "s"))
        vx = x + kw + 10
        out.append(T(vx, y, val, f"h {hu}" if hu else ""))
        if opt: out.append(T(vx + 34, y, "optional", "s"))
        ys[lv] = y
    h = 16 + rh * len(rows) + 9
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{"".join(out)}</svg>'

def trees(items):
    """(name html, hue, svg)"""
    return '<div class="trees">' + "".join(f'<div><div class="nm{" h "+hu if hu else ""}">{n}</div>{s}</div>' for n, hu, s in items) + "</div>"

def info(vals, on, email=False, opt=False):
    r = [(2, "age", vals[0], on), (2, "gender", vals[1], on)]
    if email: r.append((2, "email", vals[2], on, opt))
    return r
V = "on"
raw1 = [(1,"id",'"jhyun"',""),(1,"pswd",'"qwer"',""),(1,"info","{ }","")]
raw2 = [(1,"name",'"wshan"',""),(1,"info","{ }","")]
raw3 = [(1,"id",'"btak"',""),(1,"pswd",'"zxcv"',""),(1,"info","{ }","")]

docs = '''<div class="cols"><div class="excerpt">{"id": "jhyun",
 "pswd": "qwer",
 "info": {
   "age": 23,
   "gender": "male"}}</div><div class="excerpt">{"name": "wshan",
 "info": {
   "age": 52,
   "gender": "male",
   "email": "w@a.com"}}</div><div class="excerpt">{"id": "btak",
 "pswd": "zxcv",
 "info": {
   "age": 45,
   "gender": "male"}}</div></div>'''

# three candidate schemas for info, with their cost
def bars():
    out = []; x0 = 250; sc = 5
    for i, (nm, a, b, win) in enumerate([("Two separate schemas", 48, 30, 0), ("One schema, email optional", 30, 34, 1), ("Any keys, any values", 14, 70, 0)]):
        y = 30 + i * 44
        h = "h on" if win else ""
        out += [T(0, y + 18, nm, "h on" if win else ""), R(x0, y, a * sc, 26, f"f {h}", 0), R(x0 + a * sc, y, b * sc, 26, f"f {h} lo", 0),
                T(x0 + (a + b) * sc + 12, y + 19, f"{a} + {b} = {a+b}", "h on" if win else "b")]
    y = 176
    out += [R(x0, y - 11, 14, 14, "f", 0), T(x0 + 21, y + 1, "bits to write the schema", "s"), R(x0 + 205, y - 11, 14, 14, "f lo", 0), T(x0 + 226, y + 1, "bits to write the data with it", "s")]
    n = []; sc = 3
    for i, (nm, a, b, win) in enumerate([("Two separate schemas", 48, 30, 0), ("One schema, email optional", 30, 34, 1), ("Any keys, any values", 14, 70, 0)]):
        y = i * 58; h = "h on" if win else ""
        n += [T(0, y + 14, nm, h), R(0, y + 22, a * sc, 22, f"f {h}", 0), R(a * sc, y + 22, b * sc, 22, f"f {h} lo", 0), T((a + b) * sc + 8, y + 38, f"{a} + {b} = {a+b}", h or "b")]
    n += [R(0, 180, 14, 14, "f", 0), T(21, 192, "bits for the schema", "s"), R(170, 180, 14, 14, "f lo", 0), T(191, 192, "bits for the data", "s")]
    return svg2((188, "".join(out)), (200, "".join(n)), "Description length of three candidate schemas: 78, 64 and 84 bits")

def beam():
    out = []; W, Hh = 84, 34
    pos = {"0": (415, 20), "1": (415, 100), "2a": (200, 180), "2b": (415, 180), "2c": (630, 180),
           "a1": (120, 270), "a2": (212, 270), "a3": (304, 270), "b1": (396, 270) , "b2": (488, 270), "c1": (580, 270), "c2": (672, 270)}
    pos = {k: ((x + 45), y) for k, (x, y) in pos.items()}
    best = {("0","1"),("1","2b"),("2b","b1")}
    E = [("0","1"),("1","2a"),("1","2b"),("1","2c"),("2a","a1"),("2a","a2"),("2a","a3"),("2b","b1"),("2b","b2"),("2c","c1"),("2c","c2")]
    for a, b in sorted(E, key=lambda e: e in best):
        (xa, ya), (xb, yb) = pos[a], pos[b]
        out.append(P(f"M{xa},{ya+Hh} L{xb},{yb}", "ln h on" if (a, b) in best else "ln"))
    lab = {"0":"start","1":"65","2a":"78","2b":"64","2c":"84","a1":"150","a2":"171","a3":"196","b1":"138","b2":"151","c1":"180","c2":"205"}
    for k, (x, y) in pos.items():
        h = k in ("0","1","2b","b1"); keep = k in ("2a","2c","a1","b2")
        out += [R(x - W/2, y, W, Hh, "bx h on" if h else "bx ink" if keep else "bx"), T(x, y + 22, lab[k], "m h on" if h else "m" if keep else "m s")]
    for y, a, b in [(20, "documents", ""), (100, "leaf values", "become types"), (180, "info objects", "become a schema"), (270, "roots", "become schemas")]:
        out += [T(0, y + (22 if not b else 14), a, "b")] + ([T(0, y + 32, b, "s")] if b else [])
    return svg(312, "".join(out), "Beam search over schema states; the cheapest path ends at cost 138")

S = "Info"
body = "\n".join([
 sec("Three documents, no schema",
   docs,
   p("Two of these records are accounts, one carries only a name, and all three hold an <code>info</code> object, once with an extra email."),
   p("ReCG has to return a small set of schemas for them. One schema per document would reject every new record. \"Any object\" would accept junk. The useful answer lies between the two, and nothing in the data says where.")),
 sec("Why not start at the root",
   p("A top-down method decides the root first. At that point it sees the keys of each record, but not what stands behind <code>info</code>."),
   trees([("Top-down <span>sees</span>", "", tree([(1,"id","",""),(1,"pswd","",""),(1,"info","unknown","bad")])),
          ("", "", tree([(1,"name","",""),(1,"info","unknown","bad")])) ]).replace('<div class="nm"></div>', '<div class="nm">&nbsp;</div>'),
   trees([("Bottom-up <span>sees</span>", "", tree([(1,"id","STR",""),(1,"pswd","STR",""),(1,"info",S,V)])),
          ("", "", tree([(1,"name","STR",""),(1,"info",S,V)])) ]).replace('<div class="nm"></div>', '<div class="nm">&nbsp;</div>'),
   p("Are these one kind of record with optional keys, or two kinds? It depends on whether the two <code>info</code> values are the same thing. Top-down has to guess. ReCG works from the leaves up, so by the time it reaches the roots it already knows.")),
 sec("Leaves become types",
   trees([("First", "", tree(raw1 + info(("NUM","STR"), V))), ("Second", "", tree(raw2 + info(("NUM","STR","STR"), V, True))), ("Third", "", tree(raw3 + info(("NUM","STR"), V)))]),
   p(f"The deepest values go first: 23 becomes {H('NUM', V)}, \"male\" becomes {H('STR', V)}. Everything already turned into a schema is violet. A plain value has only one possible type, so this step has no choice to make.")),
 sec("Which info objects belong together",
   p("One level up are the three <code>info</code> objects. Their children are already types, so each object is just a short list of key and type pairs, and two objects can be compared by how much of that list they share."),
   table(["", ("First", "n"), ("Second", "n"), ("Third", "n")],
         [["First", ("0", "n"), ("0.33", "n"), ("<b>0</b>", "n hit on")], ["Second", ("0.33", "n"), ("0", "n"), ("0.33", "n")], ["Third", ("<b>0</b>", "n hit on"), ("0.33", "n"), ("0", "n")]]),
   p("First and second share two keys, both with the same type, out of three keys in total. A shared key counts once and a matching type counts once more, so the distance is <span class='nb'>1 − (2 + 2) / (2 × 3) = 0.33</span>. First and third are identical, at distance 0."),
   p("Clustering therefore puts the first and third together and leaves the second, the one with the email, on its own.")),
 sec("Three ways to write the info schema",
   p("Two clusters can be written down exactly as they are, merged, or loosened until anything fits. ReCG generates all three, from the most specific to the most general."),
   trees([("Two separate schemas", "", tree([(1,"age","NUM",""),(1,"gender","STR","")], w=110) + '<div style="height:12px"></div>' + tree([(1,"age","NUM",""),(1,"gender","STR",""),(1,"email","STR","")], w=200)),
          ("One schema, email optional", V, tree([(1,"age","NUM",V),(1,"gender","STR",V),(1,"email","STR",V,True)], root=S, hue=V)),
          ("Any keys, any values", "", tree([(1,"*","NUM or STR","")]))]),
   p("To choose, it counts bits: how long the schema is, plus how long the documents are once the schema is known. This is the minimum description length principle, MDL for short."),
   bars(),
   p(f"Two near-identical schemas are expensive to write. A schema that says almost nothing is cheap, but then every document has to spell out its own keys. The {H('merged schema', V)} has the lowest total."),
   note("The bit counts in this example are illustrative.")),
 sec("Roots come last",
   trees([("First", "", tree([(1,"id","STR",V),(1,"pswd","STR",V),(1,"info",S,V)])), ("Second", "", tree([(1,"name","STR",V),(1,"info",S,V)])), ("Third", "", tree([(1,"id","STR",V),(1,"pswd","STR",V),(1,"info",S,V)]))]),
   p(f"Now the roots can be compared, and all three hold the same {H(S, V)} schema. First and second still share only that one key out of four, so they are far apart: <span class='nb'>1 − (1 + 1) / (2 × 4) = 0.75</span>. First and third form one cluster, the second another."),
   p("Merging is allowed again, because the clusters overlap in <code>info</code>. This time it does not pay."),
   trees([(f"Kept apart <span>138 bits</span>", V, tree([(1,"id","STR",""),(1,"pswd","STR",""),(1,"info",S,V)], root="Account", w=130)), ("&nbsp;", "", tree([(1,"name","STR",""),(1,"info",S,V)], root="Name record", w=150)),
          ("Merged <span>151 bits</span>", "", tree([(1,"id","STR","",True),(1,"pswd","STR","",True),(1,"name","STR","",True),(1,"info",S,V)]))]),
   p("With <code>id</code>, <code>pswd</code> and <code>name</code> all optional, the merged schema also accepts a record with a name and a password, or with none of the three. No document looks like that, and every document now pays to say which keys it has.")),
 sec("The search as a whole",
   p("Each level offers several candidates, and each of those opens more at the next level. ReCG keeps the three cheapest at every level and drops the rest."),
   beam(),
   note("Numbers are total description length. Violet: the path that wins. Strong outline: kept in the beam. Thin outline: dropped, or not expanded further."),
   p("Three levels of nesting give three rounds. Real collections nest deeper and offer many more candidates per level, which is where the beam limit matters.")),
 sec("The schema that comes out",
   '''<div class="excerpt code h on">{"anyOf": [
   {"type": "object",
    "properties": {"id": {"type": "string"}, "pswd": {"type": "string"},
                   "info": {"$ref": "#/$defs/info"}},
    "required": ["id", "pswd", "info"]},
   {"type": "object",
    "properties": {"name": {"type": "string"}, "info": {"$ref": "#/$defs/info"}},
    "required": ["name", "info"]}],
 "$defs": {"info":
   {"type": "object",
    "properties": {"age": {"type": "number"}, "gender": {"type": "string"},
                   "email": {"type": "string"}},
    "required": ["age", "gender"]}}}</div>''',
   p("What matters is how it treats records it has never seen."),
   table(["New record", "Result"],
     [['<code>{"id": "yoon", "pswd": "1q2w", "info": {"age": 31, "gender": "f"}}</code>', ("accepted", "nw h ok")],
      ['<code>{"name": "han", "info": {"age": 50, "gender": "m", "email": "h@a.kr"}}</code>', ("accepted, with the optional email", "h ok")],
      ['<code>{"name": "x", "pswd": "y"}</code>', ("rejected, info is missing", "h bad")],
      ['<code>{"id": "a", "pswd": "b", "info": {"age": "old"}}</code>', ("rejected, age is not a number", "h bad")]])),
 sec("Results in the paper",
   facts([("+46%", "F1 score over Jxplain, the previous state of the art. Recall improves by up to 47% and precision by up to 18%."),
          ("2.11×", "faster than Jxplain on average"),
          ("−0.77", "correlation between description length and F1: across datasets, the cheaper schema tends to be the better one")]),
   p("There is a price. KReduce, which does not explore candidates, runs faster than ReCG. Very small groups of identical records can also be mistaken for outliers and generalized too far.")),
])
SLUG = "recg-worked-example"; TITLE = "ReCG: A Worked Example"
LEAD = "Three JSON documents arrive without a schema. ReCG works out what the schemas are by starting from the leaves of each document and deciding the roots last."
HTML = page(SLUG, TITLE, "ReCG: Bottom-Up JSON Schema Discovery Using a Repetitive Cluster-and-Generalize Framework, PVLDB 2024", LEAD,
  [("Paper", "https://dl.acm.org/doi/pdf/10.14778/3681954.3682019"), ("Slides", "../talks/recg-vldb2024/"), ("Poster", "../talks/recg-vldb2024/#poster"), ("Code", "https://github.com/joohyung00/recg_vldb_2024")], body, LEAD)
