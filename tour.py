"""tour.py X Y [HALF]: plan lines for the spider to eat a field of rocks round X,Y (its robots' reach is 21), and to bring it home"""
import sys
def tour(cx, cy, half=1, step=38, wait=35, home=(-6, -30), tag="t"):
    L, pts, flip = [], [], False
    for j in range(-half, half + 1):
        row = [(cx + i * step, cy + j * step) for i in range(-half, half + 1)]
        pts += row[::-1] if flip else row; flip = not flip
    for n, (x, y) in enumerate(pts):
        L += [f"  {tag}{n}: game --file ../fk/library/spider.lua go {x},{y}", "  at +4s", f"  when arrived kit-spider or time >= 400m", f"  {tag}c{n}: game --file ../fk/library/spider.lua clear radius=21", f"  at +{wait}s"]
    L += [f"  {tag}h: game --file ../fk/library/spider.lua go {home[0]},{home[1]}", "  at +4s", "  when arrived kit-spider or time >= 400m", f"  {tag}r: game --file ../fk/library/spider.lua requests construction-robot=10:10", f"  {tag}x: game --file ../fk/library/spider.lua trash unrequested=yes", "  at +90s"]
    return "\n".join(L)
if __name__ == "__main__": print(tour(int(sys.argv[1]), int(sys.argv[2])))
