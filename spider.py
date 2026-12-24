"""Plan lines for the spider."""
SP = "game --file spider.lua"
def go(*pts): return f"{SP} go " + " ".join(f"{x},{y}" for x, y in pts)
def walk(pts, step=18, secs=6):
    """walks a line of points in steps, waiting at each, so that its robots keep up"""
    out = []; (x, y) = pts[0]; out += [go((x, y)), "at +20s"]
    for (a, b) in pts[1:]:
        d = max(abs(a - x), abs(b - y)); n = max(1, round(d / step))
        for i in range(1, n + 1): out += [go((round(x + (a - x) * i / n), round(y + (b - y) * i / n))), f"at +{secs}s"]
        x, y = a, b
    return out
def ask(items, clear=True): return f"{SP} requests " + ("clear " if clear else "") + " ".join(f"{k}={v}" for k, v in items.items()) + " trash=yes"
