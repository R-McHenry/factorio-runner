"""Find places for loose machines that the router can serve: python jitter.py SRC WORLD x0,y0,x1,y1 name=dx,dy ... [tries=N] [clear=x0,y0,x1,y1] [research=..]
Shifts each named piece by up to +-dx, +-dy at random, compiles on every core, and writes the first complete design back into SRC."""
import contextlib, io, time, multiprocessing as mp, os, random, re, sys
from isle import *
LIMIT = float(os.environ.get('LIMIT', 40))
def moved(text, how):
    for n, (dx, dy) in how.items():
        text, k = re.subn(rf"(?m)^({n} = [^@]*@\()(-?\d+), (-?\d+)", lambda m: f"{m[1]}{int(m[2]) + dx}, {int(m[3]) + dy}", text); assert k == 1, n
    return text
def Counter_cells(tmp): return cells(standing_layout(elaborate(os.path.join(HERE, tmp))))
def one(a):
    src, world_, window, how, clear, kw = a; text = moved(open(os.path.join(HERE, src)).read(), how); tmp = f".j{os.getpid()}.fk"
    open(os.path.join(HERE, tmp), "w").write(text); say = io.StringIO()
    try:
        W = world(world_)
        for c in clear: W = drop(W, rect(*c))
        for f in elaborate(os.path.join(HERE, tmp)).findings:
            if not f.warning: return False, 999, text, "design " + f.msg
        with open(os.path.join(HERE, tmp)): c = Counter_cells(tmp)
        if c & (cells(W) | HARD): return False, 900, text, f"stands on {sorted(c & (cells(W) | HARD))[:9]}"
        with contextlib.redirect_stdout(say): routed(tmp, "j_", W, window=window, **kw)
    except Exception as e: return False, 800, text, (f"unrouted {type(e).__name__} {str(e)[:150]}")
    t = say.getvalue(); return ("complete=True" in t and "OVERLAP" not in t and "clash" not in t), t.count("unrouted") + t.count("short") + 5 * t.count("OVERLAP"), text, t
if __name__ == "__main__":
    src, w, win = sys.argv[1:4]; span, tries, clear, kw = {}, 48, [], {}
    for a in sys.argv[4:]:
        n, v = a.split("=")
        if n == "tries": tries = int(v)
        elif n == "clear": clear.append(tuple(map(int, v.split(","))))
        elif n == "clearpit": clear += [(-52,45,-32,54), (-18,-54,-8,-44)]
        elif n == "research": kw["research"] = v
        elif n == "hands": kw["hands"] = tuple(v.split(","))
        else: span[n] = tuple(map(int, v.split(",")))
    window = tuple(map(int, win.split(","))); rnd = random.Random(7)
    jobs = [(src, w, window, {n: ((0, 0) if i == 0 else (rnd.randint(-a, a), rnd.randint(-b, b))) for n, (a, b) in span.items()}, clear, kw) for i in range(tries)]
    best = None; t0 = time.time()
    with mp.Pool(4) as pool:
        for i, r in enumerate(pool.imap_unordered(one, jobs)):
            if time.time() - t0 > LIMIT: print("out of time after", i, "tries; the best says:\n", best[3][:1500]); pool.terminate(); break
            if best is None or r[1] < best[1]: best = r; open('/tmp/best.fk', 'w').write(r[2])
            if r[0]: open(os.path.join(HERE, src), "w").write(r[2]); print("complete after", i + 1, "tries"); pool.terminate(); break
        else: print("none of", tries, "is complete; the best says:\n", best[3][:1500])
    for f in os.listdir(HERE):
        if re.fullmatch(r"\.j\d+\.fk", f): os.remove(os.path.join(HERE, f))
