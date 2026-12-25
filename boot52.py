# from b51: the Magpie to Vulcanus and straight back, the base stands meanwhile
import json; from ship import *
SV=sys.argv[2] if len(sys.argv)>2 else 'b52'; g=Game(ROOT+'/.game/main'); o=Orbit(g,'Magpie'); LEGS=(sys.argv[1] if len(sys.argv)>1 else 'vulcanus,nauvis').split(',')
print('known',{t:g.lua(f"rcon.print(tostring(f.is_space_location_unlocked('{t}')))") for t in LEGS})
rec=','.join(f"{{station='{t}',wait_conditions={{{{type='time',compare_type='and',ticks=600}}}}}}" for t in LEGS)
q="rcon.print((p.space_location and p.space_location.name or 'way')..' '..string.format('%.2f',p.distance or 0)..' ents '..#s.find_entities_filtered{force=f}..' tiles '..s.count_tiles_filtered{name='space-platform-foundation'}..' mags '..h.get_item_count('firearm-magazine')..' plates '..h.get_item_count('iron-plate')..' leg '..p.schedule.current..' v '..math.floor(p.speed*60))"
o.lua(f"p.schedule={{current=1,records={{{rec}}}}} p.paused=false"); away=0
for i in range(200):
    g.run(20); a=o.lua(q); print(g.clock(),a,g.power(),flush=True)
    loc=a.split()[0]
    if loc!='nauvis' and not away: away=1
    if loc not in('way','nauvis') and away==1: g.save(SV+loc); away=2
    if away==2 and loc=='nauvis': break
o.lua("p.paused=true"); print(o.hold(),g.ghosts(o.surf)); g.save(SV)
