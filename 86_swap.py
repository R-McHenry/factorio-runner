"""Step 86 (278h): the coal under both small drills is gone. The big mining drill moves from the calcite to the middle of the coal field (87,000 on ten tiles square), four panels beside it; the two small drills take over the calcite. 86_swap.py GAME"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
N = importlib.import_module("80_mines"); O, M = N.O, N.M; from vulcan import *; V, SP, L, S9, P7 = O.V, O.SP, O.L, O.S9, O.P7
def up(g, x0, y0, x1, y1):
    q = f"{V}.find_entities_filtered{{force=F,area={{{{{x0},{y0}}},{{{x1},{y1}}}}},name={{'electric-mining-drill','big-mining-drill','steel-chest','solar-panel','medium-electric-pole'}}}}"
    g.lua(f"for _,e in pairs({q}) do e.order_deconstruction(F) end"); print("up", g.until(f"#{q}==0", 600, 5, "up"), L.calm(g, 60), L.trunk(g), flush=True)
def put(g, b, *at_): L.walk(g, *at_); print(L.clear(g, b), paste_on(g, "vulcanus", b), L.ghosts(g, 90), g.clock(), flush=True)
def coalsite():
    b = BP(); E(b, "big-mining-drill", -42, 80, 4, w=5, h=5); E(b, "steel-chest", -37, 82); E(b, "medium-electric-pole", -37, 80)
    for x in (-45, -42, -39, -36): E(b, "solar-panel", x, 77, w=3, h=3)
    return b
def calcitesite():
    x, y = N.X, N.Y; b = BP(); E(b, "electric-mining-drill", x+2, y+1, 4, w=3, h=3); E(b, "steel-chest", x+5, y+2); E(b, "electric-mining-drill", x+6, y+1, 12, w=3, h=3); E(b, "medium-electric-pole", x+5, y); E(b, "solar-panel", x+2, y-3, w=3, h=3); E(b, "solar-panel", x+5, y-3, w=3, h=3); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False
    M.fit(g, "solar-panel", 3); M.fit(g, "medium-electric-pole", 2); M.hand(g, M.A_, None, M.AC); print(N.aboard(g, solar_panel=2, medium_electric_pole=1))
    L.walk(g, -41, 61); P7.ask(g); up(g, -50, 55, -34, 72)
    L.walk(g, N.X+9, N.Y); up(g, N.X-1, N.Y-4, N.X+10, N.Y+6); put(g, calcitesite(), N.X+9, N.Y-5)
    put(g, coalsite(), -37, 76); L.walk(g, *S9.HOME); P7.ask(g, trash="yes")
