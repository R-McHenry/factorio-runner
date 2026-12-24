# from b50, second try: a fast hand feeds the round maker, benches first, two rockets of plates for its rounds, white packs for the labs, the base held meanwhile
LIB5=True; exec(open('boot49.py').read())
exec(open('posts.py').read()); EXTRA={'iron-plate':1400}; auto=Auto(); st.st=Study(g,['planet-discovery-gleba','planet-discovery-fulgora','laser-weapons-damage-2'],('automation','logistic','chemical','space')); st()
x_=sorted((c for c in {(a+i,b+j) for a,b in o.floor() for i,j in((1,0),(-1,0),(0,1),(0,-1))}-o.floor() if 10<=c[0]<=16 and -4<=c[1]<=7))[:10]
g.say('spare floor laid',x_,o.lua("for _,p in pairs{"+','.join(f'{{{x}+0.5,{y}+0.5}}' for x,y in x_)+"} do s.create_entity{name='tile-ghost',inner_name='space-platform-foundation',position=p,force=f} end rcon.print('ok')"))
labpacks(g,'space-science-pack',700)
lz=g.stock().get('laser-turret',0); info('start',lz,g.stock().get('battery'))
def aboard(): return {k:v for k,v in o.hold().items() if k in('firearm-magazine','iron-plate','iron-ore')}
k=0
while True:
    n=wants(); lack,m=fix(); S=g.stock(); k+=1
    if lack.get('assembling-machine-2'): shop.make({'assembling-machine-2':lack['assembling-machine-2'],'passive-provider-chest':lack.get('passive-provider-chest',0)},idle=auto,limit=90); lack,m=fix()
    if k%3==0: labpacks(g,'space-science-pack',200)
    if not n and aboard().get('firearm-magazine',0)>=1450: break
    first={q:min(v,20) for q,v in lack.items() if q not in('rocket-silo','roboport','cargo-landing-pad')}
    if S.get('battery',0)>=24 and S.get('laser-turret',0)<8: first['laser-turret']=8
    first['piercing-rounds-magazine']=150; first['firearm-magazine']=300; shop.make(first,idle=auto,limit=200)
    if g.stock().get('laser-turret',0)>=4: posts(2)
    info(k,'lack',dict(lack),'left',n,aboard(),g.queue()['p'] if g.queue()['q'] else '',g.queue()['q']); g.save('b53'+'abcd'[k%4])
g.save('b53')
