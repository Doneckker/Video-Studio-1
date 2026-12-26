#!/usr/bin/env python3
"""hookscore.py - score a YouTube hook before you waste a take on it.

Five properties, 0-100 each, and a verdict that is 60% the mean and 40% the weakest one. The
weakest-link weighting is deliberate: a hook with four strong properties and one dead one is a hook
that leaks at the dead one, and averaging hides that.

    python3 hookscore.py hooks.txt            # one hook per line, ranked
    python3 hookscore.py --hook "one line"    # score a single hook
    python3 hookscore.py --json hooks.txt     # machine-readable
    python3 hookscore.py --lang pt hooks.txt  # force Portuguese (or en); default is detected per line

Portuguese word lists and messages live in pt_br.py. The weights below are shared by both languages.

WHAT THIS CAN AND CANNOT TELL YOU. Measured against 74 real short-form hooks (first 15 seconds of
auto-captions, top-8 and bottom-8 by views across five channels): it separates deliberately bad
hooks from real ones well, and it separates a creator's own hits from their own misses barely at
all. Treat a low score as a reason to look again, never a high score as a promise.
"""
import json, os, re, sys
import pt_br

HERE = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(HERE, "hooks.json"), encoding="utf-8"))["hooks"]

FILLER = {"basically","actually","literally","just","really","very","so","kind","sort","like",
          "guys","hey","welcome","today","video","subscribe","channel"}
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","game","changer","secret",
         "powerful","ultimate","best","revolutionary","mind","blowing","unbelievable"}
CONCRETE = re.compile(r"\b(\d[\d,.]*\s?(%|k|m|x|s|m|h)?|\$\d|\d+\s?(second|minute|hour|day|week|month|year)s?)\b", re.I)
YOU = re.compile(r"\b(you|your|you're|youre|yourself)\b", re.I)
STAKE = re.compile(r"\b(lose|lost|wasting|waste|quit|fail|broke|cost|risk|before|stop|never|die|dying|dead)\b", re.I)
CURIOSITY = re.compile(r"\b(why|how|what|which|until|before|but|nobody|almost|except|reason|actually)\b", re.I)

# a hook that resolves itself has no gap left
CLOSED = re.compile(r"\b(because|so that|which means)\b", re.I)

class en:
    """The English pack. pt_br.py is the same set of names in Portuguese."""
    CODE, MATCH, NAME = "en", "match", "name"
    CONCRETE, YOU, STAKE, CURIOSITY, CLOSED = CONCRETE, YOU, STAKE, CURIOSITY, CLOSED
    words = staticmethod(lambda t: re.findall(r"[a-z0-9'%$.]+", t.lower()))
    vague = staticmethod(lambda t: sum(1 for x in en.words(t) if x in VAGUE))
    filler = staticmethod(lambda t: sum(1 for x in en.words(t) if x in FILLER))
    names = staticmethod(lambda t: [x for x in t.split()[1:] if x[:1].isupper()])
    pattern = staticmethod(lambda p: p)
    LABELS, BANDS, CUTS = {}, {}, (72, 55)
    TEXT = {"verdict": "VERDICT", "formula": "formula", "weakest": "weakest", "winner": "winner",
            "none": "no formula matched - that is usually a summary, not a hook",
            "unclassified": "Unclassified"}

def pack(t, lang=None):
    if lang: return pt_br if lang == "pt" else en
    return pt_br if pt_br.is_pt(t) else en

def specificity(t, L=en):
    if not L.words(t): return 0
    nums, vague, filler = len(L.CONCRETE.findall(t)), L.vague(t), L.filler(t)
    s = 34 + nums * 22 - vague * 16 - filler * 5
    # proper nouns that are not sentence-initial read as named things
    s += min(18, 6 * len(L.names(t)))
    return max(0, min(100, s))

def address(t, L=en):
    n = len(L.YOU.findall(t))
    first = 30 if L.YOU.search(" ".join(t.split()[:6])) else 0
    return max(0, min(100, 26 + n * 20 + first))

def stakes(t, L=en):
    n = len(L.STAKE.findall(t))
    return max(0, min(100, 22 + n * 26 + (14 if L.CONCRETE.search(t) else 0)))

def curiosity(t, L=en):
    n = len(L.CURIOSITY.findall(t))
    q = 18 if t.strip().endswith("?") else 0
    closed = -18 if L.CLOSED.search(t) else 0
    return max(0, min(100, 24 + n * 17 + q + closed))

def brevity(t, L=en):
    n = len(L.words(t))
    if n == 0: return 0
    # 9-24 words is the band a spoken hook lands in at ~150wpm inside 10 seconds
    if 9 <= n <= 24: return 100
    if n < 9:  return max(30, 100 - (9 - n) * 11)
    return max(10, 100 - (n - 24) * 7)

PROPS = [("SPECIFICITY", specificity), ("ADDRESS", address), ("STAKES", stakes),
         ("CURIOSITY", curiosity), ("BREVITY", brevity)]

def classify(t, L=en):
    best, hits = None, 0
    for f in FORMULAS:
        n = sum(1 for p in f[L.MATCH] if re.search(L.pattern(p), t, re.I))
        if n > hits: best, hits = f, n
    return (best[L.NAME] if best else L.TEXT["unclassified"]), hits

def score(t, L=en):
    parts = {n: fn(t, L) for n, fn in PROPS}
    vals = list(parts.values())
    verdict = round(0.6 * (sum(vals) / len(vals)) + 0.4 * min(vals))
    name, hits = classify(t, L)
    return parts, verdict, name, hits

def band(v, L=en): return "STRONG" if v >= L.CUTS[0] else "WORKABLE" if v >= L.CUTS[1] else "WEAK"

def report(t, parts, verdict, name, hits, L=en):
    print(f"\n  {t.strip()}")
    print(f"  {'-' * min(72, max(20, len(t.strip())))}")
    for k, v in parts.items():
        print(f"    {L.LABELS.get(k, k):<13}{v:3d}  {'#' * (v // 5)}")
    b = band(verdict, L)
    print(f"    {L.TEXT['verdict']:<13}{verdict:3d}  {L.BANDS.get(b, b)}")
    print(f"    {L.TEXT['formula']:<13}{name}" + (f"  ({matched(hits, L)})" if hits else f"  ({L.TEXT['none']})"))
    low = min(parts, key=parts.get)
    print(f"    {L.TEXT['weakest']:<13}{L.LABELS.get(low, low)} - {L.FIX[low]}")

def matched(n, L):
    if L is pt_br: return f"{n} {'padrão' if n == 1 else 'padrões'}"
    return f"{n} pattern{'s' if n != 1 else ''} matched"

FIX = {
 "SPECIFICITY": "swap one adjective for a number, a name or a date",
 "ADDRESS": "say 'you' in the first six words",
 "STAKES": "name what it costs them to keep doing it the current way",
 "CURIOSITY": "cut the half of the sentence that answers itself",
 "BREVITY": "9 to 24 words. Read it out loud and stop where you run out of breath",
}
en.FIX = FIX

def main():
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    lang = None
    if "--lang" in a:
        i = a.index("--lang"); lang = a[i + 1]; del a[i:i + 2]
    if "--hook" in a:
        lines = [a[a.index("--hook") + 1]]
    elif a and os.path.exists(a[0]):
        lines = [l for l in open(a[0], encoding="utf-8").read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1 if not a else 0)
    out = []
    for t in lines:
        L = pack(t, lang)
        parts, verdict, name, hits = score(t, L)
        out.append({"hook": t.strip(), "lang": L.CODE, "properties": parts, "verdict": verdict,
                    "band": band(verdict, L), "formula": name, "matched": hits})
    out.sort(key=lambda r: -r["verdict"])
    if as_json:
        print(json.dumps([{k: v for k, v in r.items() if k != "matched"} for r in out],
                         indent=1, ensure_ascii=False)); return
    for r in out:
        report(r["hook"], r["properties"], r["verdict"], r["formula"], r["matched"],
               pt_br if r["lang"] == "pt" else en)
    if len(out) > 1:
        L = pt_br if out[0]["lang"] == "pt" else en
        print(f"\n  {L.TEXT['winner']}: {out[0]['hook'].strip()}  ({out[0]['verdict']}, "
              f"{L.BANDS.get(out[0]['band'], out[0]['band'])})\n")

if __name__ == "__main__":
    main()
