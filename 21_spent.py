"""Step 21 (84h): blackout. The reactor's slot for spent cells was full (nothing took them out) and it stopped. A hand and a chest for the spent cells; day power from the solar panels sufficed to build them."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
def spent(): b = BP(); E(b, "inserter", -15, -13, 4); E(b, "active-provider-chest" if 0 else "passive-provider-chest", -16, -13); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.lua("for _,e in pairs(S.find_entities_filtered{name='entity-ghost',ghost_name='storage-chest'}) do e.destroy() end"); g.paste(spent()); t = g.tick()
    while g.tick()-t < 3600*60:
        g.run(60); r = g.lua("local e=S.find_entity('nuclear-reactor',{-11.5,-13.5}) local s=S.find_entity('steam-turbine',{-13.5,-3.5}) rcon.print(math.floor(e.temperature)..' '..e.status..' ghosts '..S.count_entities_filtered{name='entity-ghost'}..' day '..string.format('%.2f',S.daytime)..' roboport '..math.floor(S.find_entity('roboport',{8,8}).energy/1e6)..'MJ steam '..s.status)")
        if int(r.split()[0]) > 560: break
    print(g.clock(), r); g.run(300); print(Hand(g).status()[:400])
