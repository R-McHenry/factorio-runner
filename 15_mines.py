"""Step 15 (54h): iron ore at 1 of 1000, the ground under one of the two drills empty: a real stall. Limit raised: electric drills 4 -> 8, six of them on the field's rich middle
(the two worn-out ones are taken up). The burner drill on coal moves to fresh ground; furnaces burn solid fuel from now on."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s14 = importlib.import_module("14_efurnace"); s9 = s14.s9; from brain import *
FUEL[0] = "solid-fuel"
def iron(ys=(73, 77, 81), x=-23, top=70):
    b = BP(); belt(b, [(x, max(ys)+1), (x, top), (-15, top)])
    for y in ys:
        E(b, "electric-mining-drill", x-3, y-1, 4, w=3, h=3); E(b, "electric-mining-drill", x+1, y-1, 12, w=3, h=3)
    c = [(-12, 71), (-18, 71), (x-1, 71)]+[(x-1, y+2) for y in ys[:-1]]; poles(b, c, links=list(zip(c, c[1:]))); return b
def missing(g, n): return int(g.lua(f"rcon.print(S.count_entities_filtered{{name='entity-ghost',ghost_name='{n}'}})"))
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); targets(g, 5, electric_mining_drill=4, transport_belt=30)
    fetch(g, {"transport-belt": 30, "medium-electric-pole": 5}); spid(g, "go", "-9,71"); g.run(40)
    for x in (-15.5, -11.5): g.lua(f"S.find_entity('electric-mining-drill',{{{x},79.5}}).order_deconstruction(F)")
    g.until("S.count_entities_filtered{name='electric-mining-drill',area={{-20,75},{-8,85}}}==0", 300, 5, "old drills up"); g.paste(iron()); g.run(120); print("missing drills", missing(g, "electric-mining-drill"), g.clock(), flush=True)
    spid(g, "go", "14,4"); print(bring(g, {"electric-mining-drill": 4}, 7200), g.clock(), flush=True); targets(g, 5, electric_mining_drill=0)
    fetch(g, {"electric-mining-drill": 4}); spid(g, "go", "-9,71"); g.until("S.count_entities_filtered{name='entity-ghost',ghost_name='electric-mining-drill'}==0", 900, 10, "drills"); print(Hand(g).status()[:200], g.clock())
    spid(g, "go", "14,4"); relay(g, s9.whole(), everything=True); built(g, 300); purge(g); g.save("s15")
