# from b41: military packs by hand-fed benches, laser damage and shooting speed, more lasers on the hot posts
LIB3=True; exec(open('boot41.py').read())
info('start',{k:g.stock().get(k,0) for k in('laser-turret','stone','stone-brick','coal','battery','piercing-rounds-magazine')},g.queue())
shop.make({'military-science-pack':200},idle=st,limit=900); n=g.stock().get('military-science-pack',0); info('packs',n)
if n>=100:
    labpacks(g,'military-science-pack',n); g.lua("f.research_queue={'laser-weapons-damage-1','laser-shooting-speed-1','planet-discovery-vulcanus'}"); old=st.st; st.st=lambda:None
    for _ in range(60):
        g.run(20); st()
        if g.done('laser-weapons-damage-1'): break
    info(g.queue()); st.st=old
shop.make({'laser-turret':12,'small-electric-pole':50,'piercing-rounds-magazine':400,'gun-turret':20},idle=st,limit=600)
guard([(126,66,1),(252,42,1),(246,-26,1),(222,48,1),(168,-44,1)]); patch(); info(arms()); g.save('b42')
