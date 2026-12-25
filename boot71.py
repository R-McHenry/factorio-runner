# goes on from b69: one more rocket, for the guns. # from b64 (home from Gleba): the ship mended for Fulgora; six red circuit benches down so that the plastic reaches the rocket works
# from b52 (the Magpie home): robots again, lasers at the eastern iron field, then the field itself; the ship mended and filled
import re
s_=open('boot57.py').read(); a_=s_.index("k=0\nwhile True:") if "k=0\nwhile True:" in s_ else s_.index("while True:")
exec(s_[:a_].replace("SV='b57'","SV='b71'"))
far=lambda e:(e['y']<-104 and e['n']!='small-electric-pole') or (e['y']<-30 and e['x']>262)
near=lambda e:e['y']<-104 and e['n']!='small-electric-pole'
def hush(): g.lua("for _,p in pairs(s.find_entities_filtered{type='item-request-proxy',area={{262,-120},{340,-30}}}) do p.destroy() end")
DROP=far; EXTRA={'iron-plate':2000}; auto=Auto(); sent.clear()
def auto2(): auto(); hush()
def total(q): return int(g.lua(f"rcon.print(f.get_entity_count('{q}'))"))
adv=lambda e:e['n']=='assembling-machine-1' and 139<e['x']<160 and 6<e['y']<11
DROP=lambda e:near(e) or adv(e); EXTRA={}; auto=Auto(); sent.clear(); WANT=int(os.environ.get('MAGS','1450'))
g.lua("for _,e in pairs(s.find_entities_filtered{name='assembling-machine-1',area={{139,6},{160,11}},force=f}) do e.order_deconstruction(f) end f.research_queue={'physical-projectile-damage-3','weapon-shooting-speed-3'}")
def works():
    '''the rocket works' belts are bare (no ore from the east): steel, green and red circuits go in by hand'''
    if g.stock().get('advanced-circuit',0)<60: g.carry('advanced-circuit',200,157,13,'out')
    for l in g.lua("for _,e in pairs(s.find_entities_filtered{type='assembling-machine',force=f}) do local r=e.get_recipe() if r and (r.name=='low-density-structure' or r.name=='processing-unit') and #s.find_entities_filtered{type='item-request-proxy',position=e.position}==0 then local v=e.get_inventory(defines.inventory.crafter_input) rcon.print(r.name..' '..math.floor(e.position.x)..' '..math.floor(e.position.y)..' '..v.get_item_count('steel-plate')..' '..v.get_item_count('electronic-circuit')..' '..v.get_item_count('advanced-circuit')) end end").split('\n'):
        if not l.strip(): continue
        r,x,y,a,b,c=l.split(); x,y=int(x),int(y)
        if r[0]=='l' and int(a)<12: g.carry('steel-plate',40,x,y)
        if r[0]=='p':
            if int(b)<60: g.carry('electronic-circuit',180,x,y)
            if int(c)<8 and g.stock().get('advanced-circuit',0)>=20: g.carry('advanced-circuit',20,x,y)

g.lua("for _,p in pairs(s.find_entities_filtered{type='item-request-proxy'}) do p.destroy() end")
o.tiles(W); o.build(W); o.wire(W); info('start',need()); works.__doc__
for l in g.lua("for _,e in pairs(s.find_entities_filtered{type='assembling-machine',force=f}) do local r=e.get_recipe() local n=r and r.name=='processing-unit' and e.get_inventory(defines.inventory.crafter_input).get_item_count('advanced-circuit') or 0 if n>1 then rcon.print(math.floor(e.position.x)..' '..math.floor(e.position.y)..' '..n) end end").split('\n'):
    if l.strip(): x,y,q=map(int,l.split()); g.carry('advanced-circuit',q,x,y,'out',inv='crafter_input',name='assembling-machine-2')
g.say('northern guns down',g.lua("local n=0 for _,e in pairs(s.find_entities_filtered{name='gun-turret',force=f,area={{-40,-270},{110,-160}}}) do e.order_deconstruction(f) n=n+1 end rcon.print(n)")); g.run(75); info('adv',g.stock().get('advanced-circuit')); fix(); g.run(40)
def reds(first=False):
    '''cable and green circuits by hand into the red circuit benches that still stand; plastic lies on their belt'''
    L=[l.split() for l in g.lua("for _,e in pairs(s.find_entities_filtered{type='assembling-machine',force=f}) do local r=e.get_recipe() if r and r.name=='advanced-circuit' and #s.find_entities_filtered{type='item-request-proxy',position=e.position}==0 then local v=e.get_inventory(defines.inventory.crafter_input) rcon.print(math.floor(e.position.x)..' '..math.floor(e.position.y)..' '..v.get_item_count('copper-cable')..' '..v.get_item_count('electronic-circuit')) end end").split('\n') if l.strip()]
    for x,y,c,e_ in L:
        if int(e_)<8: g.carry('electronic-circuit',30,int(x),int(y))
        if int(c)<16 and g.stock().get('copper-cable',0)>=60: g.carry('copper-cable',60,int(x),int(y))
    return L
st.t=0; st()
k=0
while k<int(os.environ.get('TURNS','30')):
    k+=1; n=wants(); lack,m=fix(); S=g.stock(); A=aboard()
    if not need() and A.get('firearm-magazine',0)>=WANT: break
    shop.fetch({'low-density-structure':60}) if g.lua("local e=s.find_entity('iron-chest',{217.5,14.5}) rcon.print(e and e.get_item_count('low-density-structure') or 0)")!='0' else None; g.carry('processing-unit',50,213,18,'out') if False else None
    c_=S.get('construction-robot',0)
    if c_: g.carry('construction-robot',min(25,c_),91,-15)
    w_=Counter({i:min(v,100) for i,v in n.items() if i not in EXTRA}); w_.update({q:min(v,15) for q,v in lack.items() if q not in('rocket-silo','cargo-landing-pad') and not (q=='roboport' and S.get('advanced-circuit',0)<45)})
    reds(); w_['copper-cable']+=300; w_['firearm-magazine']+=50; w_['piercing-rounds-magazine']+=100
    if not g.done('physical-projectile-damage-3'): w_['military-science-pack']=60
    if total('construction-robot')<100: w_['construction-robot']=10
    works(); shop.fetch({'processing-unit':50}) if S.get('processing-unit',0)<40 and k%3==1 else None; shop.make(dict(w_),idle=auto,limit=150); n_=g.stock().get('military-science-pack',0)
    if n_>=50: labpacks(g,'military-science-pack',n_)
    info(k,'lack',dict(lack),'gone',sum(m.values()),'left',n,aboard(),'pu',g.stock().get('processing-unit'),'lds',g.stock().get('low-density-structure'),si.ready(),g.queue()); g.save('b71'+'wxyz'[k%4])
g.save('b71')
