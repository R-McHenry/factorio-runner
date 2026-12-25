# goes on where boot58 stopped
# from b52 (the Magpie home): robots again, lasers at the eastern iron field, then the field itself; the ship mended and filled
import re
s_=open('boot57.py').read(); a_=s_.index("k=0\nwhile True:") if "k=0\nwhile True:" in s_ else s_.index("while True:")
exec(s_[:a_].replace("SV='b57'","SV='b63'"))
far=lambda e:(e['y']<-104 and e['n']!='small-electric-pole') or (e['y']<-30 and e['x']>262)
near=lambda e:e['y']<-104 and e['n']!='small-electric-pole'
def hush(): g.lua("for _,p in pairs(s.find_entities_filtered{type='item-request-proxy',area={{262,-120},{340,-30}}}) do p.destroy() end")
DROP=far; EXTRA={'iron-plate':2000}; auto=Auto(); sent.clear()
def auto2(): auto(); hush()
def total(q): return int(g.lua(f"rcon.print(f.get_entity_count('{q}'))"))
EXTRA={}; DROP=far; hush(); Q=['physical-projectile-damage-3','weapon-shooting-speed-3','laser-weapons-damage-1','physical-projectile-damage-4']
def queue(): g.lua("f.research_queue={"+','.join(f"'{t}'" for t in Q if not g.done(t))+"}")
info('start'); g.carry('advanced-circuit',200,157,13,'out'); g.carry('advanced-circuit',200,157,13,'out'); g.run(60)
shop.make({'roboport':2,'small-electric-pole':40},idle=auto,limit=300); fix(); g.run(60); info(g.stock().get('roboport'),g.stock().get('advanced-circuit'))
shop.make({'construction-robot':25},idle=auto,limit=400); c_=g.stock().get('construction-robot',0); g.say('robots',c_)
if c_: g.carry('construction-robot',min(c_,25),91,-15); g.run(30)
queue(); g.save('b63a'); shop.fetch({'stone-brick':1500}); k=0; done_=0
while k<int(os.environ.get('TURNS','12')):
    k+=1; lack,m=fix(); S=g.stock()
    w_=Counter({q:min(v,15) for q,v in lack.items() if q not in('rocket-silo','cargo-landing-pad') and not (q=='roboport' and S.get('advanced-circuit',0)<45)})
    w_['piercing-rounds-magazine']+=60; w_['military-science-pack']=S.get('military-science-pack',0)+100
    shop.make(dict(w_),idle=auto,limit=300); n=g.stock().get('military-science-pack',0)
    if n>=40: labpacks(g,'military-science-pack',n); done_+=n
    queue(); info(k,'packs so far',done_,'lack',dict(lack),'gone',sum(m.values()),aboard(),g.queue()); g.save('b63'+'wxyz'[k%4])
    if g.done('physical-projectile-damage-3') and g.done('weapon-shooting-speed-3'): break
g.save('b63')
