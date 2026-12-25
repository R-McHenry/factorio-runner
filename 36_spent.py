"""Second game, step 36 (66h34): the same blackout as in the first game (its step 21): fifty spent cells fill the reactor's slot, nothing took them out, it stopped, and all robots with it.
The spider's own robots need no grid: they take up the plain hand at the trunk's end (iron's) and set it down at the reactor with a chest. Rebuilding: run this right after step 16, long before the slot fills."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; from brain import *
def spent(hand="inserter"): b = BP(); E(b, hand, -15, -13, 4); E(b, "passive-provider-chest", -16, -13); return b
def heat(g): return g.lua("local e=S.find_entity('nuclear-reactor',{-11.5,-13.5}) local r=S.find_entity('roboport',{8,8}) rcon.print(math.floor(e.temperature)..' ghosts '..S.count_entities_filtered{name='entity-ghost'}..' day '..string.format('%.2f',S.daytime)..' roboport '..math.floor(r.energy/1e6)..'MJ spent '..e.get_burnt_result_inventory().get_item_count())")
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.studies = False
    if g.lua("rcon.print(S.find_entity('roboport',{8,8}).status==defines.entity_status.no_power and 1 or 0)") == "1":
        spid(g, "go", "-4,3"); g.run(20); g.lua("S.find_entity('inserter',{-13.5,17.5}).order_deconstruction(F)"); print("hand taken up", g.until("not S.find_entity('inserter',{-13.5,17.5})", 300, 5), flush=True)
    g.paste(spent())
    for k in range(60):
        g.run(20); r = heat(g)
        if k % 5 == 0: print(g.clock(), r, flush=True)
        if int(r.split()[0]) > 600: break
    g.run(200); print(g.clock(), heat(g), flush=True); spid(g, "go", "14,4")
    s34 = importlib.import_module("34_trunk"); print("hand back", g.paste(s34.trunk())); g.run(120); g.save("s36"); print(g.tell())
