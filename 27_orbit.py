"""Step 27: the science platform. Assembler 1 leaves Nauvis for it: its block and cell come down, assembler 3 has taken its list over. Four of the kit's six solar panels go up too."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s26 = importlib.import_module("26_silo"); s19 = s26.s19; from space import *
FLOOR = 80
def orbit(g):
    return g.lua("""for _,p in pairs(F.platforms) do local s=p.surface local h='' local a={} if p.hub and p.hub.valid then for _,c in pairs(p.hub.get_inventory(1).get_contents()) do h=h..c.name..'='..c.count..' ' end for _,e in pairs(s.find_entities_filtered{type={'entity-ghost','tile-ghost'}}) do a[e.ghost_name]=(a[e.ghost_name] or 0)+1 end end rcon.print(p.name..' state '..p.state..' hub '..h..' ghosts '..serpent.line(a)) end
local st={} for k,v in pairs(defines.rocket_silo_status) do st[v]=k end for _,e in pairs(S.find_entities_filtered{name='rocket-silo'}) do rcon.print('silo '..st[e.rocket_silo_status]..' parts '..e.rocket_parts..' launched '..F.rockets_launched) end""")
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); h = Hand(g)
    targets(g, 10, processing_unit=150, rocket_fuel=60, electric_engine_unit=40, concrete=200); targets(g, 15, low_density_structure=100, space_platform_starter_pack=1, cargo_landing_pad=1, crusher=1, asteroid_collector=1, space_platform_foundation=FLOOR)
    if g.lua("rcon.print(#F.platforms)") == "0": g.lua("F.create_space_platform{name='Orbit',planet='nauvis',starter_pack='space-platform-starter-pack'}")
    print("up", g.until("(function() for _,p in pairs(F.platforms) do return p.surface and p.hub and p.hub.valid end end)()", 200000, 60, "platform up"), g.clock(), orbit(g), flush=True)
    targets(g, 15, space_platform_starter_pack=0)
    sf = g.lua("for _,p in pairs(F.platforms) do rcon.print(p.surface.name) end"); print(paste_on(g, sf, science())); join(g, sf); g.paste(s26.pad()); g.until("#S.find_entities_filtered{name='cargo-landing-pad'}==1", 200000, 60, "pad"); packs_down(g); targets(g, 15, cargo_landing_pad=0); targets(g, 10, concrete=0)
    g.save("s27a")
