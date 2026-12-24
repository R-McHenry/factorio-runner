"""Step 22: after the blackout: panels and roboport cut off as an island (the wire tool), so the robots get what sun there is; joined again when the hand stands."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
CUT = [((8.5, 11.5), (.5, 12.5)), ((12.5, 7.5), (13.5, -.5))]
def wire(g, join):
    for a, c in CUT:
        g.lua(f"local w=defines.wire_connector_id.pole_copper local a=S.find_entity('medium-electric-pole',{{{a[0]},{a[1]}}}).get_wire_connector(w,true) local c=S.find_entity('medium-electric-pole',{{{c[0]},{c[1]}}}).get_wire_connector(w,true) "+("a.connect_to(c)" if join else "a.disconnect_from(c)"))
look = "local e=S.find_entity('nuclear-reactor',{-11.5,-13.5}) local h=S.find_entity('fast-inserter',{-14.5,-12.5}) rcon.print(math.floor(e.temperature)..' '..e.status..' ghosts '..S.count_entities_filtered{name='entity-ghost'}..' day '..string.format('%.2f',S.daytime)..' roboport '..math.floor(S.find_entity('roboport',{8,8}).energy/1e6)..'MJ hand '..tostring(h and h.status))"
if __name__ == "__main__":
    g = Game(sys.argv[1]); wire(g, False); t = g.tick(); n = 0
    while g.lua("rcon.print(S.find_entity('fast-inserter',{-14.5,-12.5}) and S.find_entity('passive-provider-chest',{-15.5,-12.5}) and 1 or 0)") == "0" and g.tick()-t < 3600*90: g.run(30); n += 1; n % 20 or print(g.clock(), g.lua(look), flush=True)
    print("built", g.clock(), g.lua(look)); wire(g, True); t = g.tick(); n = 0
    while float(g.lua("rcon.print(S.find_entity('nuclear-reactor',{-11.5,-13.5}).temperature)")) < 600 and g.tick()-t < 3600*90: g.run(30); n += 1; n % 20 or print(g.clock(), g.lua(look), flush=True)
    print(g.clock(), g.lua(look))
