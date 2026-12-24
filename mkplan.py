"""mkplan.py NAME: plans/NAME.px -> plans/NAME.plan. A .px line `put LABEL [LAYOUT]` is the paste of a layer with the wires that hook it to the grid."""
import sys, os, re
H = os.path.dirname(os.path.abspath(__file__))
for n in sys.argv[1:]:
    out = []
    for l in open(f"{H}/plans/{n}.px"):
        m = re.match(r"(\s*\[?\s*)hook (\S+)\s*$", l)      # a layer's wires once more, when what it hangs on came after it
        if m: out.append(f"{m[1]}game --file ../lua/hook.lua {open(f'{H}/layouts/{m[2]}.hook').read().strip()}"); continue
        if l.strip().startswith("include "): out += open(f"{H}/plans/{l.split()[1]}").read().rstrip().split("\n"); continue
        m = re.match(r"(\s*\[?\s*)put (\S+)(?: (\S+))?\s*$", l)
        if not m: out.append(l.rstrip("\n")); continue
        lay = m[3] or m[2]; ind = " " * len(m[1])
        out.append(f"{m[1]}{m[2]}: paste ../layouts/{lay}.fkp @0,0 ghosts")
        h = f"{H}/layouts/{lay}.hook"; h = open(h).read().strip() if os.path.exists(h) else ""
        if h: out.append(f"{ind}game --file ../lua/hook.lua {h}")
    open(f"{H}/plans/{n}.plan", "w").write("\n".join(out) + "\n")
