from common import *
Q1, Q2, OK, BAD = "c2", "on", "ok", "bad"
CARD = {"H": (0, 98, 270, 90), "L": (430, 26, 350, 126), "M": (430, 184, 350, 90)}
LINK = {"L": "M270,126 L429,90", "M": "M270,162 L429,228"}
CARDN = {"H": (0, 2, 358, 90), "L": (44, 132, 314, 126), "M": (44, 284, 314, 90)}      # phone: one column
LINKN = {"L": "M26,92 V194 H43", "M": "M10,92 V328 H43"}
NAME = {"H": "Hannibal Hamlin", "L": "Abraham Lincoln", "M": "Lincoln Memorial"}
COMP = {"h1": ("H", 0, "paragraph: his term of office"), "l4": ("L", 0, "paragraph: a letter to Mary Owens"), "l2": ("L", 1, "table: Lincoln's cabinet"), "m1": ("M", 0, "image: the statue and the wall behind it")}
def draw(card, link, anchor, hop, st, dead):
    o = [P(d, f"ar h {hop[1]}" if hop and hop[0] == k else "ar") for k, d in link.items()]
    for k, (x, y, w, h) in card.items():
        o += [R(x, y, w, h, "bx ink" if anchor == k else "bx"), T(x + 14, y + 26, NAME[k], "b")]
        if anchor == k: o.append(T(x + w - 14, y + 26, "anchor", "e s"))
    for c, (k, i, s) in COMP.items():
        x, y, w = card[k][:3]; hu = st.get(c)
        o += [R(x + 12, y + 42 + i * 40, w - 24, 34, f"bx h {hu}" if hu else "area"), T(x + 24, y + 64 + i * 40, s, f"h {hu}" if hu else "s")]
    if dead: x, y, w = card["L"][:3]; o.append(T(x + w / 2, y - 10, "no link leaves this page", "m h bad"))
    return "".join(o)
def graph(anchor=None, hop=None, st={}, label="", dead=False):
    """st: component -> hue. hop: (target, hue). Hamlin links to both others; Lincoln links nowhere."""
    a = (anchor, hop, st, dead)
    return svg2((278, draw(CARD, LINK, *a)), (378, draw(CARDN, LINKN, *a)), label)

ROW = [["0", "", "planner", "question split in two", ("done", "h ok")],
       ["1", "who served with Hamlin", "vector search, all pages", "Hamlin, paragraph", ("right", "h ok")],
       ["2", "words behind him", "vector search, from Hamlin", "Lincoln, letter to Mary Owens", ("wrong", "h bad")],
       ["3", "words behind him", "vector search, inside Lincoln", "Lincoln, cabinet table", ("wrong", "h bad")],
       ["4", "", "planner", "second subquery rewritten", ("done", "h ok")],
       ["5", "words behind the statue of Lincoln", "LLM reranking, from Hamlin", "Memorial, image", ("right", "h ok")]]
def log(*i): return table([("Step", "nw"), "Looking for", "How", "Result", "Verdict"], [ROW[k] for k in i])

def tiers():
    o = []
    for r, (nm, out) in enumerate([("choose a page", "page"), ("choose a component in it", "result")]):
        y = 26 + r * 112
        o += [T(0, y + 32, nm, "b"), R(200, y, 170, 52), T(285, y + 32, "vector search", "m"), P(f"M370,{y+26} H459", "ar"), R(460, y, 190, 52, "bx h on"), T(555, y + 32, "LLM reranking", "m h on"),
              P(f"M650,{y+26} H699", "ar"), T(708, y + 31, out, "")]
    o += [P("M735,68 V100 H285 V137", "ar"), T(555, 18, "off, until a step fails", "m h on"), T(285, 18, "always on", "m s")]
    n = []
    for r, (nm, out) in enumerate([("choose a page", "page"), ("choose a component in it", "result")]):
        y = 34 + r * 118
        n += [T(56 if r else 0, y - 9 if r else 14, nm, "b"), R(0, y, 116, 46), T(58, y + 28, "vector search", "m"), P(f"M116,{y+23} H155", "ar"), R(156, y, 122, 46, "bx h on"), T(217, y + 28, "LLM reranking", "m h on"), P(f"M278,{y+23} H309", "ar"), T(314, y + 28, out)]
    n += [T(217, 26, "off, until a step fails", "m h on")]
    n.append(P("M331,72 V112 H40 V151", "ar"))
    return svg2((198, "".join(o)), (200, "".join(n)), "Two tiers, each with vector search followed by optional LLM reranking")

def wall():
    L = [("IN THIS TEMPLE", 3), ("AS IN THE HEARTS OF THE PEOPLE", 7), ("FOR WHOM HE SAVED THE UNION", 6), ("THE MEMORY OF ABRAHAM LINCOLN", 5), ("IS ENSHRINED FOREVER", 3)]
    o = [R(0, 0, 780, 196, "area", 6), T(700, 28, "words so far", "s m")]; tot = 0
    for i, (s, n) in enumerate(L):
        assert len(s.split()) == n; tot += n; y = 56 + i * 29
        o += [T(330, y, s, "m l"), T(700, y, str(tot), "m l h ok" if i == 4 else "m l")]
    assert tot == 24
    n = [R(0, 0, 360, 190, "area", 6), T(336, 26, "words so far", "s e")]; tot = 0
    for i, (s, c) in enumerate(L):
        tot += c; y = 54 + i * 28; n += [T(150, y, s, "m"), T(336, y, str(tot), "e h ok" if i == 4 else "e")]
    return svg2((196, "".join(o)), (190, "".join(n)), "The inscription behind the statue has 24 words")

q = lambda t, hu: f'<b class="h {hu}">{t}</b>'
body = "\n".join([
 sec("A question that needs a photo",
   f'<p class="ask">How many words is the <u class="{Q2}">writing behind the statue</u> of the <u class="{Q1}">president who served with Vice President Hannibal Hamlin</u>?</p>',
   graph(label="Three linked pages: Hannibal Hamlin links to Abraham Lincoln and to the Lincoln Memorial"),
   p("The answer is on the wall of the Lincoln Memorial, visible in a photo. The search moves between pages along links. Hamlin's page links to both Lincoln and the Memorial. Lincoln's page links to neither.")),
 sec("Make a plan",
   table(["Subquery", "Status"], [[q("Who served with Hannibal Hamlin?", Q1), "next"], [q("How many words is the writing behind him?", Q2), "waiting"]]),
   p("The planner splits the question in two before touching any page. The second half says \"him\", because at this point nobody knows who that is. This small gap will cost two steps.")),
 sec("The first hop works",
   graph(anchor="H", st={"h1": OK}, label="Search lands on Hamlin's paragraph, which is correct"),
   p(f"With no page to start from, the first subquery searches everything and lands on Hamlin's own page: he served from 1861 to 1865, during Lincoln's first term. An evaluator checks the result and accepts it. The president is {q('Lincoln', Q1)}."),
   log(1),
   p("Hamlin's page is now the anchor, the page the next hop leaves from. Every step is written to a history like this one.")),
 sec("The second hop fails",
   graph(anchor="L", hop=("L", BAD), st={"l4": BAD}, label="The search follows the link to Lincoln and picks a paragraph about a letter, which is wrong"),
   '<div class="excerpt h bad">"In August 1837, Lincoln wrote Mary Owens a letter half-jokingly proposing marriage…"</div>',
   p(f"The search follows the link to Lincoln and asks for {q('the writing behind him', Q2)}. Vector search returns a paragraph about a letter he wrote. The words are close, the meaning is not. The evaluator rejects it."),
   log(2)),
 sec("And fails again",
   graph(anchor="L", st={"l4": BAD, "l2": BAD}, dead=True, label="A second wrong component on Lincoln's page, which has no outgoing link"),
   p("Now the anchor is Lincoln's page, and no link leaves it. The retry can only look around the same page, and comes back with a table of his cabinet."),
   log(3),
   p("Ordinary backtracking would undo these two steps and try another branch, having learned nothing. Here they stay on record.")),
 sec("Failure becomes feedback",
   p("The planner is called again, and this time it reads the history."),
   log(1, 2, 3),
   p("The history shows two things. The president is Lincoln, so \"him\" can be replaced. And Lincoln's own page has been tried twice without success, so the writing must be somewhere else. The planner rewrites the subquery:"),
   table(["", "Second subquery"], [["Before", "How many words is the writing behind him?"], ["After", q("How many words is the writing behind the statue of Lincoln?", Q2)]])),
 sec("Spend more only after a failure",
   p("The history also changes how the next hop searches. A hop first picks a page, then a component on it. Each choice starts with a vector search, which is cheap, and can be followed by an LLM that reads the candidates, which is not."),
   tiers(),
   p("The first three hops ran on vector search alone. Two failures in a row are the reason to pay for the LLM now.")),
 sec("Back to Hamlin, then out again",
   graph(anchor="M", hop=("M", OK), st={"m1": OK}, label="From Hamlin the search takes the other link to the Lincoln Memorial and finds the image"),
   p("The anchor goes back to Hamlin's page, the last place with another way out, and the search takes the other link. On the Memorial page the LLM reads the candidates and picks the photo of the statue and the wall behind it. The evaluator accepts."),
   wall(),
   p("Both subqueries are answered, so the search stops. The writing has <b>24 words</b>.")),
 sec("The whole run",
   log(0, 1, 2, 3, 4, 5),
   p("Steps 2 and 3 found nothing, and step 5 would not have happened without them.")),
 sec("Results in the paper",
   facts([("+22.0%", "Recall@10 over LILaC, averaged over MultimodalQA, MMCoQA and WebQA. MRR@10 improves by 18.6%."),
          ("+12.9%", "Recall@10 over IRCoT, the strongest agentic baseline"),
          ("33 to 45%", "of questions need at least one backtrack. After it, 67 to 77% of them still reach perfect Recall@10.")]),
   p("The care costs time. The search is 5 to 7 times slower than LILaC, which calls an LLM only once per question. Against IRCoT it takes 26% less time on WebQA and somewhat more on the other two.")),
])
SLUG = "failure-is-feedback-worked-example"; TITLE = "Failure is Feedback: A Worked Example"
LEAD = "A search agent takes two wrong turns on the way to an answer. This page follows the run step by step, to show how the wrong turns lead it to the right one."
HTML = page(SLUG, TITLE, "Failure is Feedback: History-Aware Backtracking for Agentic Traversal in Multimodal Graphs, ICML 2026", LEAD,
  [("Project", "https://failureisfeedback.github.io/"), ("arXiv", "https://arxiv.org/abs/2602.03432"), ("Slides", "../talks/nyu-2026-05/"), ("Poster", "../talks/fif-icml2026/")], body, LEAD)
