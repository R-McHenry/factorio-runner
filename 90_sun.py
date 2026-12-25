"""Step 90 (304h): ten more solar panels north of Vulcanus' base (limit raised after a real stall: the one chemical plant spent two turns of five on steam and plastic was the ceiling of everything). 90_sun.py GAME"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
D = importlib.import_module("82_doors"); O, M = D.O, D.M; from vulcan import *; V, SP, L, S9, P7 = O.V, O.SP, O.L, O.S9, O.P7
def sun():
    """world cells"""
    b = BP()
    for y in (-67, -63):
        for x in (-11, -8, -5, -2, 1): E(b, "solar-panel", x, y, w=3, h=3)
    p = [E(b, "medium-electric-pole", *q) for q in ((-8, -64), (0, -64), (2, -59))]; b.wire(p[0], 5, p[1], 5); b.wire(p[1], 5, p[2], 5); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False; b = sun(); need = M.lack(g, b); need.pop("x"); print(need)
    for n, c in need.items(): M.fit(g, n, c)
    M.hand(g, M.A_, None, M.AC); print(D.aboard(g, **{n.replace("-", "_"): c for n, c in need.items()})); L.walk(g, 0, -56); print(paste_on(g, "vulcanus", b), L.ghosts(g, 60), M.lack(g, b))
    g.lua(f"local p={V}.find_entity('medium-electric-pole',{{2.5,-58.5}}) local q={V}.find_entity('medium-electric-pole',{{2.5,-51.5}}) local c=defines.wire_connector_id.pole_copper p.get_wire_connector(c,true).connect_to(q.get_wire_connector(c,true))"); g.run(5)
    print(g.clock(), g.lua(f"local n,k=0,0 local net={V}.find_entity('medium-electric-pole',{{2.5,-51.5}}).electric_network_id for _,e in pairs({V}.find_entities_filtered{{name='solar-panel',force=F}}) do if e.electric_network_id==net then n=n+1 end end rcon.print(n..' panels in the base net')")); L.walk(g, *S9.HOME); P7.ask(g, trash="yes")
