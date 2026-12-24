# from b50: the Magpie stands; two rockets of plates for its rounds, white packs for the labs, the base held meanwhile
LIB5=True; exec(open('boot49.py').read())
exec(open('posts.py').read()); EXTRA={'iron-plate':2000}; auto=Auto(); st.st=Study(g,['planet-discovery-gleba','planet-discovery-fulgora','laser-weapons-damage-2'],('automation','logistic','chemical','space')); st()
g.save('b50'); labpacks(g,'space-science-pack',700)
lz=g.stock().get('laser-turret',0); info('start',lz,g.stock().get('battery'))
def aboard(): return {k:v for k,v in o.hold().items() if k in('firearm-magazine','iron-plate','iron-ore')}
k=0
while True:
    n=wants(); lack,m=fix(); S=g.stock(); k+=1
    if not n and aboard().get('firearm-magazine',0)>=1400: break
    first={q:min(v,20 if q=='gun-turret' else v) for q,v in lack.items() if q not in('rocket-silo','roboport')}
    if S.get('battery',0)>=24 and S.get('laser-turret',0)<8: first['laser-turret']=8
    first['piercing-rounds-magazine']=150; first['firearm-magazine']=300; shop.make(first,idle=auto,limit=200)
    if g.stock().get('laser-turret',0)>=4: posts(2)
    info(k,'lack',dict(lack),'left',n,aboard(),g.queue()['p'] if g.queue()['q'] else '',g.queue()['q']); g.save('b51'+'abcd'[k%4])
g.save('b51')
