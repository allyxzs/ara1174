
import json, sys
from .core import DEMO, build_plan, result_for

def grafico_svg():
    p = build_plan(**DEMO)
    bars = []
    for i, lv in enumerate(p["levels"]):
        x = 45 + i * 68; h = lv["level"] * 6.2
        bars.append(
            "<rect x='%d' y='%.0f' width='52' height='%.0f' rx='9' fill='#facc15'/>"
            "<text x='%d' y='272' fill='#fde68a' font-family='sans-serif' font-size='14'>W%d</text>"
            "<text x='%d' y='%.0f' fill='#f4f6fb' font-family='sans-serif' font-size='14'>%.0f</text>"
            % (x, 250 - h, h, x + 12, lv["week"], x + 10, 238 - h, lv["level"]))
    return ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 740 300' width='740' height='300'>"
            "<rect width='740' height='300' rx='20' fill='#1a1503'/>"
            "<text x='30' y='42' fill='#f4f6fb' font-family='sans-serif' font-size='22' font-weight='bold'>"
            "ARA 1174 — gradual plan, level per week (demo)</text>" + "".join(bars) + "</svg>\n")

def report(data, lang):
    r = result_for(data, lang)
    print("%s: %d%%" % (r["headline"], r["score"]))
    for line in r["lines"]:
        print("  " + line)

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang"); lang = args[i + 1]; del args[i:i + 2]
    if not args:
        print("usage: ara1174 demo|plan <file.json>|grafico [out.svg]|serve|--version [--lang en|pt|es]", file=sys.stderr)
        return 2
    cmd = args[0]
    if cmd in ("--version", "version"):
        print("ara1174 1.0.0")
    elif cmd == "demo":
        print("ARA 1174 — Physical Accessibility Plan (demo, 2026-12-17)")
        report(DEMO, lang)
    elif cmd == "plan":
        if len(args) < 2:
            print("usage: ara1174 plan <file.json>", file=sys.stderr); return 2
        with open(args[1], encoding="utf-8") as f:
            report(json.load(f), lang)
    elif cmd == "grafico":
        svg = grafico_svg()
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as f: f.write(svg)
        else:
            sys.stdout.write(svg)
    elif cmd == "serve":
        from .server import serve; serve()
    else:
        print("unknown command", file=sys.stderr); return 2
    return 0
