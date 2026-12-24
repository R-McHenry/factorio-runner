# from b46: the rear groups step over the front ones until the nest is gone
LIB3=True; exec(open('boot46.py').read().split("info('start')")[0])
patch_first=bill(miss()); print(patch_first)
for x,y,k,box_ in ((140,92,2,(108,78,118,95)),(148,94,2,(118,76,123,95)),(150,102,3,(120,78,131,95)),(140,106,2,(128,82,137,95))):
    F=foes(g,B)
    if not F: break
    g.say('back',back(*box_)); g.run(25)
    n=g.stock().get('laser-turret',0)//4
    # aim 21 short of the nearest nest, from the front pole
    guard([(x,y,min(k+1,n))]); g.run(20); st(); g.say(near(),len(foes(g,B)),g.stock().get('laser-turret'),[q for q in foes(g,B) if 'spawner' in q[0]])
info(); g.save('b47')
