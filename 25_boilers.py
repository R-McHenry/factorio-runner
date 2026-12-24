"""Step 25 (101h): uranium cells run out (9 left) and a blackout is behind us: power's limit raised by two boilers and two more of the kit's turbines. They burn the solid fuel nobody else wants:
robots fill a storage chest filtered for it, hands and a short belt feed the boilers. The reactor stays as the reserve (its hand waits for a cold core)."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s18 = importlib.import_module("18_storage"); from brain import *
def boilers():
    b = BP(); pipes(b, [(-6, -12), (-6, -12)]); pipes(b, [(-2, -12), (-2, -12)])
    for x in (-5, -1): E(b, "boiler", x, -13, w=3, h=2); E(b, "steam-turbine", x, -18, w=3, h=5)
    E(b, "storage-chest", -4, -10, request_filters=dict(sections=[dict(index=1, filters=[dict(index=1, name="solid-fuel", quality="normal", comparator="=", count=0)])]))
    E(b, "inserter", -4, -11, 8); E(b, "inserter", -3, -10, 12); belt(b, [(-2, -10), (0, -10)]); E(b, "inserter", 0, -11, 8)
    c = [(-9, -1), (-5, -4), (-5, -9), (-2, -14)]; poles(b, [(-5, -9), (-2, -14), (-5, -4)], links=[((-5, -4), (-5, -9)), ((-5, -9), (-2, -14))]); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); h = Hand(g); learn(g); relay(g, s18.s9.whole(), r5={"boiler": 2, "stone-furnace": 3, "storage-chest": 0, "passive-provider-chest": 0, "active-provider-chest": 0}); spid(g, "requests", "clear", "solid-fuel=2600:2600")
    print("boilers", bring(g, {"boiler": 2}, 7200), g.clock(), flush=True); targets(g, 5, boiler=0, stone_furnace=0); g.lua("S.find_entity('storage-chest',{32.5,6.5}).order_deconstruction(F)")
    b = boilers(); print(g.paste(b)); built(g, 3600, "boilers"); g.lua("local a=S.find_entity('medium-electric-pole',{-4.5,-3.5}) local c=S.find_entity('medium-electric-pole',{-3.5,1.5}) local w=defines.wire_connector_id.pole_copper a.get_wire_connector(w,true).connect_to(c.get_wire_connector(w,true))")
    g.run(300); print(h.status()[-900:]); g.save("s25")
