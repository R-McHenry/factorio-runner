# from b44d: every idle laser to the south-east, the nest beside the coal plant cleared from there
LIB3=True; exec(open('boot45.py').read())
B=(128,100,172,130)
def near(): return g.lua(f"local a,c=0,0 for _,e in pairs(s.find_entities_filtered{{name='laser-turret',area={{{{104,76}},{{175,112}}}}}}) do a=a+1 if e.energy>1e5 then c=c+1 end end rcon.print(a..' lasers '..c..' charged; units '..#s.find_entities_filtered{{force='enemy',type='unit',area={{{{90,70}},{{190,140}}}}}})")
info('start')
g.say('moved',back(24,-147,48,-130)+back(-4,-192,24,-168)+back(20,-227,30,-215)+back(280,-84,314,-48)+back(240,24,262,48)+back(214,-40,240,-20)+back(120,-40,146,-20)+back(-72,15,-60,24))
shop.make({'small-electric-pole':80,'laser-turret':40,'gun-turret':15},idle=st,limit=150); info('lasers',g.stock().get('laser-turret'))
for x,y,k in ((114,86,2),(120,82,2),(126,84,3)):
    guard([(x,y,k)]); g.say(near(),len(foes(g,B)),g.stock().get('laser-turret'))
for _ in range(4): g.run(30); st(); g.say(near(),len(foes(g,B)))
for x,y,k in ((132,88,2),(136,92,3),(144,92,3)):
    guard([(x,y,k)]); g.run(20); st(); g.say(near(),len(foes(g,B)),g.stock().get('laser-turret'))
info(foes(g,B)); g.save('b46')
