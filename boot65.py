# from b64 (home from Gleba): the ship mended for Fulgora; six red circuit benches down so that the plastic reaches the rocket works
# from b52 (the Magpie home): robots again, lasers at the eastern iron field, then the field itself; the ship mended and filled
import re
s_=open('boot57.py').read(); a_=s_.index("k=0\nwhile True:") if "k=0\nwhile True:" in s_ else s_.index("while True:")
exec(s_[:a_].replace("SV='b57'","SV='b65'"))
far=lambda e:(e['y']<-104 and e['n']!='small-electric-pole') or (e['y']<-30 and e['x']>262)
near=lambda e:e['y']<-104 and e['n']!='small-electric-pole'
def hush(): g.lua("for _,p in pairs(s.find_entities_filtered{type='item-request-proxy',area={{262,-120},{340,-30}}}) do p.destroy() end")
DROP=far; EXTRA={'iron-plate':2000}; auto=Auto(); sent.clear()
def auto2(): auto(); hush()
def total(q): return int(g.lua(f"rcon.print(f.get_entity_count('{q}'))"))
adv=lambda e:e['n']=='assembling-machine-1' and 139<e['x']<160 and 6<e['y']<11
DROP=lambda e:far(e) or adv(e); hush(); EXTRA={'iron-plate':1300}; auto=Auto(); sent.clear(); WANT=int(os.environ.get('MAGS','1450'))
g.lua("for _,e in pairs(s.find_entities_filtered{name='assembling-machine-1',area={{139,6},{160,11}},force=f}) do e.order_deconstruction(f) end f.research_queue={'physical-projectile-damage-3','weapon-shooting-speed-3'}")
o.tiles(W); o.build(W); o.wire(W); info('start',need()); k=0
while k<int(os.environ.get('TURNS','30')):
    k+=1; n=wants(); lack,m=fix(); S=g.stock(); A=aboard()
    if not need() and A.get('firearm-magazine',0)>=WANT: break
    shop.fetch({'low-density-structure':140}) if k%2 else None
    c_=S.get('construction-robot',0)
    if c_: g.carry('construction-robot',min(25,c_),91,-15)
    w_=Counter({i:min(v,100) for i,v in n.items() if i not in EXTRA}); w_.update({q:min(v,15) for q,v in lack.items() if q not in('rocket-silo','cargo-landing-pad') and not (q=='roboport' and S.get('advanced-circuit',0)<45)})
    w_['piercing-rounds-magazine']+=60
    if not g.done('physical-projectile-damage-3'): w_['military-science-pack']=60
    if total('construction-robot')<100: w_['construction-robot']=10
    shop.make(dict(w_),idle=auto,limit=200); n_=g.stock().get('military-science-pack',0)
    if n_>=50: labpacks(g,'military-science-pack',n_)
    info(k,'lack',dict(lack),'gone',sum(m.values()),'left',n,aboard(),'lds',g.stock().get('low-density-structure'),si.ready(),g.queue()); g.save('b65'+'wxyz'[k%4])
g.save('b65')
