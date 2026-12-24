import re; s=open('boot28.py').read(); exec(compile(s[:s.index("calm();")],'boot28','exec'))
s=open('boot27.py').read(); exec(s[s.index("def miss("):s.index("def quietly")])
from launch import *
import bench as _b; sbill=bill; bill=_b.bill
DROP=lambda e:False
def patch():
    """what biters broke, both networks"""
    for q in w.gone.get('island',[]): g.lua(f"local e=s.find_entity('{q['n']}',{{{q['x']},{q['y']}}}) if e then e.order_deconstruction(f) end")
    if int(g.power().split()[-1])<60: g.say('POWER LOST'); raise SystemExit
    m=[e for e in miss() if e['n']!='chemical-plant' and not (e['x']<2 and e['y']>63) and not (e['x']<-34 and 18<e['y']<46) and not DROP(e)]; k={i:c for i,c in bill(m).items() if g.stock().get(i,0)<c}
    S=g.stock(); now=[]                                   # what storage holds goes up at once, benches before all else
    for e in sorted(m,key=lambda e:(e['n'] not in('assembling-machine-2','passive-provider-chest','inserter','roboport','medium-electric-pole','small-electric-pole'),e['n']=='gun-turret')):
        i=SIZE[e['n']][3]
        if S.get(i,0)>0: S[i]-=1; now.append(e)
    if m: g.lua("for _,e in pairs(s.find_entities_filtered{type='entity-ghost',force=f}) do if e.ghost_name~='spidertron' then e.destroy() end end")
    if now: g.build(now); g.run(20)
    guns=k.pop('gun-turret',0)
    if k: shop.make(k,idle=st,limit=400)
    if guns: shop.make({'gun-turret':guns},idle=st,limit=300)
    rest=[e for e in m if e not in now]
    if rest: g.build(rest)
    info('patched',bill(m))
def big(item,parts,k=0):
    shop.make({i:n for i,n in parts.items() if i in('concrete','space-platform-foundation')},idle=st); x,y=BIG[k]; g.recipe(x+1,y+1,item); load(g,x-2,y+1,parts,st)
    for _ in range(80):
        g.run(5)
        if g.stock().get(item): break
    info(item,g.stock().get(item))
si=Silo(g,SILO[0]+4,SILO[1]+4)
if __name__=='__main__' and not globals().get('LIB'):
    big('cargo-landing-pad',{'steel-plate':25,'processing-unit':10,'concrete':200}); raise_stage(g,shop,'pad',w,st,wait=600)
    g.say(g.lua(f"local e=s.find_entities_filtered{{name='cargo-landing-pad'}}[1] if not e then rcon.print('no pad') return end local lp=e.get_logistic_point(defines.logistic_member_index.cargo_landing_pad_requester) local c=lp.sections_count>0 and lp.get_section(1) or lp.add_section() c.set_slot(1,{{value={{type='item',name='space-science-pack',quality='normal',comparator='='}},min=1600}}) rcon.print('asked')"))
    for _ in range(40):
        g.run(15); st()
        if g.stock().get('space-science-pack',0)>=1500: break
    g.say('white packs down',g.stock().get('space-science-pack')); labpacks(g,'space-science-pack',min(1500,g.stock().get('space-science-pack',0))); g.run(120)
    st.st=Study(g,['space-platform-thruster','planet-discovery-vulcanus'],('automation','logistic','chemical','space')); st.st(); g.save('b34a')
    patch(); info(g.queue(),{k:g.stock().get(k,0) for k in('steel-plate','rocket-fuel','processing-unit','low-density-structure','electric-engine-unit')}); g.save('b34')
