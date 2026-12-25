# from b80n14: a second workshop of nine plain benches beside the iron and copper chests (31-42,30-44), so that robots no longer carry two plates over 120 tiles.
# Then rounds and guns from it, and red and green packs carried to the labs by the construction robots
LIB3=True; s_=open('boot80.py').read(); exec(s_[:s_.index("queue(); labpacks(")])
DROP=far
Q=['automobilism','stronger-explosives-1','modular-armor','inserter-capacity-bonus-1','advanced-combinators','braking-force-1','fluid-wagon','elevated-rail','automated-rail-transportation','quality-module']
g.lua("f.research_queue={}"); queue()
NEW=[(x,y) for y in (30,35,40) for x in (31,35,39)]
w=World() if False else None
def E_(n,x,y,d=0): return {'n':n,'x':x,'y':y,'d':d}
shop.make({'passive-provider-chest':10,'small-electric-pole':25},idle=st,limit=200)
ents=[]
for x,y in NEW: ents+=[E_('assembling-machine-1',x+1.5,y+1.5),E_('inserter',x+1.5,y+3.5,0),E_('passive-provider-chest',x+1.5,y+4.5)]
ents+=[E_('small-electric-pole',x+.5,y+.5) for y in (33,38,43) for x in (34,38)]
print(g.lua("local o={} for _,e in pairs(s.find_entities_filtered{type='electric-pole',area={{18,24},{52,52}},force=f}) do o[#o+1]=e.name:sub(1,5)..e.position.x..','..e.position.y end rcon.print(table.concat(o,' '))"))
print('bad',g.build(ents)); g.run(90)
print(g.lua("local o={} for _,e in pairs(s.find_entities_filtered{area={{31,30},{43,45}}}) do o[#o+1]=e.name:sub(1,9)..(e.name=='entity-ghost' and e.ghost_name or '')..math.floor(e.position.x)..','..math.floor(e.position.y)..(e.type=='inserter' and ' d'..e.direction..' en'..e.energy..' to '..e.drop_position.y or '')..' ' end rcon.print(table.concat(o,' '))"))
g.save('b81a')
