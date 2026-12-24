"""Wires longer than a wire reaches (the game drops them without a word). FILES..."""
import sys, re
for f in sys.argv[1:]:
    for l in open(f):
        m = re.match(r"w \S+ (red|green|copper) (\S+) (\S+)", l)
        if m:
            p = [re.search(r"@(-?[\d.]+),(-?[\d.]+)", q) for q in m.groups()[1:]]
            if all(p):
                a, b = [(float(q[1]), float(q[2])) for q in p]; d = ((a[0]-b[0])**2 + (a[1]-b[1])**2) ** .5
                if d > (9.99 if m[1] == "copper" or "pole" in l else 9.99): print("TOO LONG", f, round(d, 1), l.strip()[:150])
