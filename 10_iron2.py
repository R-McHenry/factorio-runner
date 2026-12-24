"""Step 10 (24h40): the iron drill's ground is mined out and iron plates stand at 0, a real stall. Limit raised: electric drills 2 -> 3.
Two on iron now, either side of the lengthened belt; the worn-out one is taken up and set down again."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
def iron(ys=(79,), top=71, sides=(-1, 1)):
    b = BP(); y1 = max(ys); belt(b, [(-14, y1), (-14, top+1)])
    for y in ys:
        for s in sides: E(b, "electric-mining-drill", -14+2*s-1, y-1, 4 if s < 0 else 12, w=3, h=3)
    c = [(-12, top)]+[(-12, y-3) for y in ys]; poles(b, c, links=list(zip(c, c[1:]))); return b
def gone(g, x, y, name): return g.until(f"S.find_entity('{name}',{{{x},{y}}})==nil", 600, 5, f"{name} out")
def move(g, old, ys, top):
    """old: the worn drills' centres; the spider goes along, its robots work beyond the base's reach"""
    fetch(g, {"transport-belt": 10, "medium-electric-pole": 2}); spid(g, "go", f"-7,{top-4}"); g.run(60)
    for x, y in old: g.lua(f"S.find_entity('electric-mining-drill',{{{x},{y}}}).order_deconstruction(F)")
    for x, y in old: gone(g, x, y, "electric-mining-drill")
    g.paste(iron(ys, top)); g.run(90)
    n = lambda: int(g.lua("rcon.print(S.count_entities_filtered{name='entity-ghost',ghost_name='electric-mining-drill'})"))
    print("drills still missing", n(), g.clock(), flush=True); return n()
if __name__ == "__main__":
    g = Game(sys.argv[1] if len(sys.argv) > 1 else "main"); learn(g)
    if move(g, [(-13.5, 74.5)], (79,), 71):
        spid(g, "go", "14,4"); targets(g, 5, electric_mining_drill=1); print(bring(g, {"electric-mining-drill": 1}, 7200), g.clock()); targets(g, 5, electric_mining_drill=0)
        fetch(g, {"electric-mining-drill": 1}); spid(g, "go", "-7,69"); g.until("S.count_entities_filtered{name='entity-ghost',ghost_name='electric-mining-drill'}==0", 900, 10, "second drill")
    spid(g, "go", "14,4"); print(g.lua("rcon.print(S.count_entities_filtered{name='electric-mining-drill'})"), "electric drills", g.clock()); g.save("s10")
