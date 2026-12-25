# from b52 (the Magpie home): robots again, lasers at the eastern iron field, then the field itself; the ship mended and filled
import re
s_=open('boot57.py').read(); a_=s_.index("k=0\nwhile True:") if "k=0\nwhile True:" in s_ else s_.index("while True:")
exec(s_[:a_].replace("SV='b57'","SV='b58'"))
far=lambda e:(e['y']<-104 and e['n']!='small-electric-pole') or (e['y']<-30 and e['x']>262)
near=lambda e:e['y']<-104 and e['n']!='small-electric-pole'
def hush(): g.lua("for _,p in pairs(s.find_entities_filtered{type='item-request-proxy',area={{262,-120},{340,-30}}}) do p.destroy() end")
DROP=far; EXTRA={'iron-plate':1000}; auto=Auto(); sent.clear()
def auto2(): auto(); hush()
def total(q): return int(g.lua(f"rcon.print(f.get_entity_count('{q}'))"))
info('start',total('laser-turret'),g.stock().get('battery'))
g.say('moved',back(-30,-84,0,-66)+back(68,-60,96,-26)); hush()
shop.make({'construction-robot':40,'small-electric-pole':40},idle=auto2,limit=420); n=g.stock().get('construction-robot',0); g.say('robots made',n)
for x,y in ((172,14),(142,-14)):
    if n>0: z=g.carry('construction-robot',min(25,n),x-1,y-1); n-=z.get('asked',0)
g.run(60); info(g.stock().get('laser-turret')); g.save('b58a')
lay([(-14,-70,1),(92,-34,1),(100,-38,1)])
guard([(256,-60,1),(270,-58,1),(284,-52,1),(284,-76,1)]); info('field'); g.save('b58b')
DROP=near; auto2=auto; k=0
while k<int(os.environ.get('TURNS','14')):
    n=wants(); lack,m=fix(); S=g.stock(); k+=1
    w_=Counter({i:min(v,50) for i,v in n.items() if i not in EXTRA}); w_.update({q:min(v,20) for q,v in lack.items() if q not in('rocket-silo','cargo-landing-pad') and not (q=='roboport' and S.get('advanced-circuit',0)<45)})
    w_['piercing-rounds-magazine']+=100; w_['firearm-magazine']+=200
    if S.get('battery',0)>=24 and S.get('laser-turret',0)<8: w_['laser-turret']=8
    shop.make(dict(w_),idle=auto,limit=200); lay(HOT); blue(18)
    info(k,'lack',dict(lack),'gone',sum(m.values()),'left',n,aboard(),g.queue()); g.save('b58'+'wxyz'[k%4])
g.save('b58')
