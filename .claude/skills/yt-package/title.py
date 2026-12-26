#!/usr/bin/env python3
"""title.py - lint a YouTube title and thumbnail pairing before you publish it.

    python3 title.py --title "..." --thumb "AI RAN IT"
    python3 title.py titles.txt            # one per line, ranked
    python3 title.py --title "..." --json
    python3 title.py --title "..." --lang pt   # force Portuguese (or en); default is detected

The pairing is the unit, not the title. A title that repeats the thumbnail text wastes half the
click surface, and that is the single most common mistake this checks for.

Length: YouTube truncates around 60 characters on desktop search and around 40 on a mobile home
feed. Both limits are reported because they are different failures - a desktop truncation loses the
tail, a mobile one can lose the subject.
"""
import json, re, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "yt-script"))
import pt_br  # noqa: E402  (Portuguese word lists, shared with hookscore.py)

DESKTOP, MOBILE, HARD = 60, 40, 100
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","ultimate","best","powerful",
         "secret","revolutionary","mindblowing","epic","perfect","complete","everything"}
STOP = {"the","a","an","of","for","to","in","on","and","or","is","are","with","your","you","my","i",
        "this","that","it","how","what","why"}

def words(t): return re.findall(r"[a-z0-9']+", t.lower())

def check(title, thumb=None, lang=None):
    t = title.strip()
    if (lang == "pt") if lang else pt_br.is_pt(t): return check_pt(t, thumb)
    n = len(t)
    issues, good = [], []
    if n > HARD: issues.append(("length", f"{n} characters - YouTube's hard limit is {HARD}"))
    elif n > DESKTOP: issues.append(("length", f"{n} characters - desktop search cuts near {DESKTOP}"))
    else: good.append(f"{n} characters, inside the {DESKTOP}-character desktop cut")
    if n > MOBILE:
        head = t[:MOBILE].rsplit(" ", 1)[0]
        issues.append(("mobile", f'a mobile feed shows about "{head}..." - check the subject survives'))
    caps = [w for w in t.split() if len(w) > 2 and w.isupper()]
    if len(caps) > 2: issues.append(("shouting", f"{len(caps)} all-caps words - two is the ceiling before it reads as spam"))
    elif caps: good.append(f"{len(caps)} all-caps word for emphasis")
    v = [w for w in words(t) if w in VAGUE]
    if v: issues.append(("vague", f"{', '.join(sorted(set(v)))} - swap for a number, a name or a date"))
    nums = re.findall(r"\d[\d,.]*%?", t)
    if nums: good.append(f"carries a concrete figure ({', '.join(nums[:3])})")
    else: issues.append(("no-number", "no number, date or name - the most reliable single fix"))
    if t.endswith("?"): good.append("open question in the title")
    front = [w for w in words(t)[:3] if w not in STOP]
    if not front: issues.append(("front-load", "the first three words are all filler - move the subject forward"))
    if thumb:
        tw, hw = set(words(t)) - STOP, set(words(thumb)) - STOP
        shared = tw & hw
        if shared:
            issues.append(("duplicate", f"thumbnail repeats the title on {', '.join(sorted(shared))} - "
                                        "the thumbnail should say what the title does not"))
        else:
            good.append("thumbnail and title carry different words")
        if len(words(thumb)) > 4:
            issues.append(("thumb-length", f"{len(words(thumb))} words on the thumbnail - three is the ceiling at feed size"))
    return result(t, issues, good)

def result(t, issues, good):
    score = max(0, min(100, 100 - 14 * len(issues) + 4 * len(good)))
    return {"title": t, "chars": len(t), "score": score, "issues": issues, "good": good}

def check_pt(t, thumb=None):
    """As mesmas regras em português. Muda uma: nome próprio vale tanto quanto número, como a própria
    mensagem original diz ("no number, date or name"), e sigla de jogo não conta como grito."""
    n = len(t)
    issues, good = [], []
    if n > HARD: issues.append(("tamanho", f"{n} caracteres; o limite do YouTube é {HARD}"))
    elif n > DESKTOP: issues.append(("tamanho", f"{n} caracteres; a busca no computador corta perto de {DESKTOP}"))
    else: good.append(f"{n} caracteres, cabe na busca do computador ({DESKTOP})")
    if n > MOBILE:
        head = t[:MOBILE].rsplit(" ", 1)[0]
        issues.append(("celular", f'no celular aparece "{head}..."; veja se o assunto sobrevive ao corte'))
    caps = [w for w in re.findall(r"[^\W\d_]{3,}", t) if w.isupper() and w not in pt_br.SIGLAS]
    if len(caps) > 2: issues.append(("grito", f"{len(caps)} palavras em maiúsculas; mais de duas parece spam"))
    elif caps: good.append(f"ênfase em maiúsculas: {', '.join(caps)}")
    v = {w.lower() for w in pt_br.VAGUE_TITLE.findall(t)}
    if v: issues.append(("vago", f"{', '.join(sorted(v))}; troque por um número, um nome ou uma data"))
    nums, names = [m.group().strip() for m in pt_br.CONCRETE.finditer(t)], pt_br.names(t)
    if nums: good.append(f"traz um número ({', '.join(nums[:3])})")
    if names: good.append(f"traz um nome ({' '.join(names[:4])})")
    if not nums and not names: issues.append(("sem-número", "nenhum número, data ou nome; é o conserto mais certeiro"))
    if t.endswith("?"): good.append("termina com pergunta aberta")
    if not [w for w in pt_br.words(t)[:3] if w not in pt_br.STOP]:
        issues.append(("começo", "as três primeiras palavras não dizem nada; traga o assunto para a frente"))
    if thumb:
        key = lambda s: {pt_br.fold(w): w for w in pt_br.words(s) if w not in pt_br.STOP}
        tw, hw = key(t), key(thumb)
        shared = sorted(tw[k] for k in tw.keys() & hw.keys())
        if shared: issues.append(("repetido", f"a capa repete o título em: {', '.join(shared)}; a capa deve dizer o que o título não diz"))
        else: good.append("capa e título usam palavras diferentes")
        k = len(pt_br.words(thumb))
        if k > 4: issues.append(("capa-longa", f"{k} palavras na capa; no tamanho do feed, o teto é três"))
    return result(t, issues, good)

def show(r):
    print(f'\n  "{r["title"]}"')
    print(f"  {r['chars']} chars   score {r['score']}/100")
    for k, m in r["issues"]: print(f"    x  {k:<12} {m}")
    for m in r["good"]:      print(f"    ok              {m}")

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    thumb = a[a.index("--thumb") + 1] if "--thumb" in a else None
    lang = None
    if "--lang" in a:
        i = a.index("--lang"); lang = a[i + 1]; del a[i:i + 2]
    if "--title" in a:
        rows = [check(a[a.index("--title") + 1], thumb, lang)]
    elif a and os.path.exists(a[0]):
        rows = [check(l, thumb, lang) for l in open(a[0], encoding="utf-8").read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1)
    rows.sort(key=lambda r: -r["score"])
    if as_json: print(json.dumps(rows, indent=1, ensure_ascii=False)); return
    for r in rows: show(r)
    print()

if __name__ == "__main__":
    main()
