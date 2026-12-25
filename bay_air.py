"""A Drop without trains: some of its chests become requester chests, and the robots do what the wagons did. Same hands, same belts, same wire; when trains come again both fill it."""
from s22_walls import *
import tap
def bay(r, x0, y0, x1, y1, item, n=4, each=400):
    C = sorted(r.js(f"local o={{}} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{name='steel-chest',force='player',area={{{{{x0},{y0}}},{{{x1},{y1}}}}}}}) do local h=0 for _,i in pairs(game.surfaces.nauvis.find_entities_filtered{{type='inserter',position=e.position,radius=1.2}}) do if i.pickup_target==e then h=1 end end o[#o+1]={{e.position.x,e.position.y,h}} end return o"), key=lambda c: (-c[2], c[0], c[1]))
    r.say("chests of the bay", C); pick = C[::max(1, len(C) // n)][:n]; S = Sheet2()
    r.wait(lambda: r.stock("requester-chest") >= n, "requester chests", every=20 * SEC, limit=1) if False else None
    for x, y, _ in pick: r.decon(int(x), int(y), int(x), int(y), ["steel-chest"]); S.put("requester-chest", x, y)
    import time
    for _ in range(40):
        time.sleep(.5)
        if r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='steel-chest',to_be_deconstructed=true}) do n=n+1 end rcon.print(n)") == "0": break
    r.lay(S, f"{item} by air"); return pick
def ask(r, pick, item, each): return r.lua("local n=0 for _,q in pairs{" + ",".join(f"{{{x},{y}}}" for x, y, *_ in pick) + f"}} do local e=game.surfaces.nauvis.find_entities_filtered{{name='requester-chest',position=q,radius=.4}}[1] if e then local S=e.get_logistic_sections() local c=S.sections[1] or S.add_section() c.set_slot(1,{{value={{type='item',name='{item}',quality='normal',comparator='='}},min={each}}}) n=n+1 end end rcon.print(n)")
if __name__ == "__main__":
    r = Run(log=False); f = "/home/runner/factorio-toolkit/challenge/bay_air.json"
    if sys.argv[1] == "lay":
        json.dump(bay(r, 113, 12, 131, 17, "copper-plate"), open(f, "w"))
    if sys.argv[1] == "ask": r.say("bays that ask", ask(r, json.load(open(f)), "copper-plate", 600))
