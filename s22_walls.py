"""Stage 22: the hours from 55:43 a second time. The first time ended at 61:30-62:20: steel, plates and forty-six builders had gone into an iron mine under attack, while
the southern fire had a hole at (85,75) and sixty biters came through the southwest. The order now: the timetable, the ring closed, walls before it, light in the east, and only then the rest.
Runs from s17h2: python s22_walls.py s17h2 all"""
from s21_fire import *
import s16_space
def lab_lua(r, name): return r.lua(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lab", name + ".lua")).read())
def walls(r):
    """Two rows of stone from the northwest round the southwest corner and along the south, twelve tiles before the turrets: who chews stone stands in the fire."""
    no = power.taken(r, -70, -60, 130, 100); S = Sheet2()
    for k in (0, 1):
        for y in range(-45, 91 + k): S.tile("stone-wall", -62 - k, y) if (-62 - k, y) not in no else None
        for x in range(-61, 121): S.tile("stone-wall", x, 90 + k) if (x, 90 + k) not in no else None
    return S
def let_go(r):
    """The iron mine is not worth another builder: drills and guns that fall there are not drawn again. Belts and poles are."""
    return r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='entity-ghost',area={{243,-130},{420,-10}}}) do local g=e.ghost_name if g=='electric-mining-drill' or g:find('turret') or e.position.x>312 then e.destroy() n=n+1 end end rcon.print(n)")
FORT = [(-54, 74), (-40, 84), (8, 84), (60, 82), (-56, 34), (-56, 10), (100, 82)]
def anew(r, sp, w, g):
    r.say(lab_lua(r, "_x")); r.say(lab_lua(r, "_n")); south_pipe(r); r.lay(side_door(r), "side door"); S, _, _ = mine_h(r); r.lay(S, "the second home row"); r.lay(walls(r), "walls"); let_go(r)
    look = post(r, sp, w, g); w.only = True; w.later = (); w.want = {"repair-pack": 100}; w.farx = 245
    def hook(): look(); let_go(r)
    home = lambda *k: {i: n for i, n in bill_of_ghosts(r, -75, -90, 345, 95).items() if any(q in i for q in k)}
    laser_post(r, 332, 52, port=True)
    def ok():
        w.first = {**home("pipe", "flame", "pole", "wall"), "electric-mining-drill": 14, "transport-belt": 40, "medium-electric-pole": 30}
        return not home("pipe", "flame", "pole")
    w.until(ok, "the ring closed and the poles up", limit=60 * MIN, hook=hook); r.save("s22a")
def forts(r, sp, w, g):
    look = post(r, sp, w, g); w.want = {"repair-pack": 100, "piercing-rounds-magazine": 300, "construction-robot": 15}; w.later = (); w.farx = 245
    def hook(): look(); let_go(r)
    home = lambda *k: {i: n for i, n in bill_of_ghosts(r, -75, -90, 345, 95).items() if any(q in i for q in k)}
    for x, y in FORT: laser_post(r, x, y)
    w.only = True
    def ok(): w.first = {**home("pipe", "flame", "pole", "wall", "laser", "roboport"), "medium-electric-pole": 30}; return not {k: v for k, v in home("laser", "wall", "flame").items() if v > 4}
    w.until(ok, "walls and lasers", limit=90 * MIN, hook=hook); w.first = {}; w.only = False; r.save("s22b")
if __name__ == "__main__":
    r, sp, w, g = begin21(sys.argv[1]); a = sys.argv[2]
    if a == "all": anew(r, sp, w, g); a = "forts"
    if a == "forts": forts(r, sp, w, g); a = "se"
    if a == "se": southeast(r, sp, w, g); a = "iron"
    if a == "iron": s16_space.send(r, {"iron-plate": 500}); r.save("s22c"); a = "keep2"
    if a[:4] == "keep": keep21(r, sp, w, g, float(a[4:] or 1), "s22d")
