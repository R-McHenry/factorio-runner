"""The noodle is the days one after another; a net that several days feed or draw from is gathered here from `more NET: a -> b` lines."""
import os, sys, subprocess, re
HERE = os.path.dirname(os.path.abspath(__file__))
def write(upto):
    text, src, dst, order = [], {}, {}, []
    for f in sorted(os.listdir(os.path.join(HERE, "days"))):
        if int(f[:2]) > upto: continue
        p = os.path.join(HERE, "days", f)
        t = open(p).read() if f.endswith(".fk") else subprocess.run([sys.executable, p], capture_output=True, text=True, check=True, env={**os.environ, "PYTHONPATH": HERE}).stdout
        for l in t.splitlines():
            if m := re.match(r"gone (.*)", l):      # a dead thing is taken up: instances and whole nets, by name
                dead = set(m[1].split()); text = [x for x in text if x.split(" = ")[0] not in dead]
                for n in dead & set(order): order.remove(n); src.pop(n); dst.pop(n)
                continue
            if m := re.match(r"less (\w+): (.*)", l):
                for x in m[2].split(","):
                    x = x.strip()
                    for v in (src, dst): v[m[1]] = [y for y in v[m[1]] if y.split(" rate")[0] != x]
                continue
            m = re.match(r"more (\w+): (.*?) ?-> ?(.*)", l)
            if not m: text.append(l); continue
            n, a, b = m.groups(); b = b.split("#")[0].strip()
            if n not in order: order.append(n)
            src.setdefault(n, []).extend(x.strip() for x in a.split(",") if x.strip()); dst.setdefault(n, []).extend(x.strip() for x in b.split(",") if x.strip())
    imp = [l for l in text if l.startswith("import")]; rest = [l for l in text if not l.startswith("import")]
    open(os.path.join(HERE, "noodle.fk"), "w").write("\n".join(rest[:1] + imp + rest[1:] + ["", "# the long nets"] + [f"net {n}: {', '.join(src[n])} -> {', '.join(dst[n])}" for n in order]) + "\n")
