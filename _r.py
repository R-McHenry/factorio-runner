from s19_power import *
r=Run(log=False); no=power.taken(r,60,-20,110,20)
S=Sheet2(); n=0
for x,y in [(86,y) for y in range(8,15)]+[(76,y) for y in range(-6,6)]+[(65,y) for y in range(-5,5)]:
    if (x,y) not in no and n<8: S.tile("storage-chest",x,y); n+=1
print(r.stock("storage-chest"), n); r.lay(S,"storage by the benches")
print(r.lua("local c=game.surfaces.nauvis.find_entities_filtered{name='storage-chest',position={9.5,11.5},radius=.6}[1] c.storage_filter='logistic-robot' rcon.print(serpent.line(c.get_inventory(1).get_contents()))")[:600])
