"""Second game, step 38 (70h): 17 fuel cells left, two an hour burnt. The first boiler (one of its kind, no limit raised) shares the one turbine and burns the solid fuel the relief makes (12,000 lying about).
No request chest is left for it, so the reactor's own chest asks for solid fuel as well; the reactor's hand cannot take it, the boiler's hand takes nothing else."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
def boiler():
    b = BP(); E(b, "boiler", -20, -12, 8, w=3, h=2); E(b, "inserter", -17, -12, 4, use_filters=True, filters=[dict(index=1, name="solid-fuel", quality="normal", comparator="=")])
    pipes(b, [(-21, -12), (-21, -9)]); E(b, "pipe-to-ground", -19, -10, 0); E(b, "pipe-to-ground", -19, -6, 8); pipes(b, [(-19, -5), (-16, -5), (-16, -1), (-14, -1)])
    E(b, "medium-electric-pole", -17, -10); return b
look = "for _,e in pairs(S.find_entities_filtered{name={'boiler','steam-turbine','nuclear-reactor'}}) do local s='' for k,v in pairs(e.type~='reactor' and e.get_fluid_contents() or {}) do s=s..k..' '..math.floor(v)..' ' end local f=e.type~='reactor' and e.get_fluid(1) or {} rcon.print(e.name..' '..e.status..' '..s..' T '..tostring(f.temperature or e.temperature)) end"
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); h = Hand(g)
    targets(g, 5, boiler=1, pipe=30, stone_furnace=1); print("boiler", bring(g, {"boiler": 1}, 20000), g.clock(), flush=True); targets(g, 5, boiler=0, pipe=20, stone_furnace=0)
    b = boiler(); print(g.paste(b), len(b.ents)); p = "defines.wire_connector_id.pole_copper"
    h.request(-16, -12, {"uranium-fuel-cell": 1, "solid-fuel": 100}); built(g, 1800, "boiler")
    g.lua(f"S.find_entity('medium-electric-pole',{{-16.5,-9.5}}).get_wire_connector({p},true).connect_to(S.find_entity('medium-electric-pole',{{-11.5,-9.5}}).get_wire_connector({p},true))"); g.run(300); print(g.lua(look)); g.save("s38")
