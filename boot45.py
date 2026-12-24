# from b36c: piercing rounds into every gun, idle lasers to the east and south-east, spares for the workshop, then the haul (boot36) goes on
import sys,os
LIB=True; exec(open('boot34.py').read())
LIB2=True; t=open('boot37.py').read(); exec(t[t.index('from lasers'):t.index('st.st=Study')]); exec(t[t.index('def back'):t.index('if not globals')])
st.st=Study(g,['planet-discovery-vulcanus'],('automation','logistic','chemical','space')); st.st()
def pierce(least=10):
    """guns that hold common rounds get piercing ones: the robot takes the old out as it brings the new"""
    pr=g.stock().get('piercing-rounds-magazine',0)-g.owed().get('piercing-rounds-magazine',0); n=max(0,pr//least)
    return g.lua(f"""local n,k={n},0 for _,e in pairs(s.find_entities_filtered{{name='gun-turret',force=f}}) do if k>=n then break end
local v=e.get_inventory(defines.inventory.turret_ammo) local h=v[1].valid_for_read and v[1].name local c=v.get_item_count()
if (h~='piercing-rounds-magazine' or c<6) and not s.find_entity('item-request-proxy',e.position) then
 local at={{in_inventory={{{{inventory=defines.inventory.turret_ammo,stack=0,count=h=='piercing-rounds-magazine' and {least}-c or {least}}}}}}}
 local t={{name='item-request-proxy',position=e.position,force=f,target=e,modules={{{{id={{name='piercing-rounds-magazine'}},items=at}}}}}}
 if h and h~='piercing-rounds-magazine' then t.removal_plan={{{{id={{name=h}},items={{in_inventory={{{{inventory=defines.inventory.turret_ammo,stack=0,count=c}}}}}}}}}} end
 s.create_entity(t) k=k+1 end end rcon.print(k)""")
def arms(): return g.lua("local c={} for _,e in pairs(s.find_entities_filtered{name='gun-turret',force=f}) do local v=e.get_inventory(defines.inventory.turret_ammo) local q=v[1].valid_for_read and v[1].name or 'none' c[q]=c[q] or {0,0} c[q][1]=c[q][1]+1 c[q][2]=c[q][2]+v.get_item_count() end rcon.print(serpent.line(c))")
common=st.rounds
def both(least=10):
    pierce()
    if g.stock().get('piercing-rounds-magazine',0)<10: common()
st.rounds=both
def packs(n,techs):
    shop.make({'military-science-pack':n},idle=st,limit=900); n=g.stock().get('military-science-pack',0); info('packs',n)
    if n<50: return
    labpacks(g,'military-science-pack',n); old=st.st; st.st=lambda:None
    g.lua("f.research_queue={"+','.join(f"'{t}'" for t in techs)+",'planet-discovery-vulcanus'}")
    for _ in range(45):
        g.run(20); st()
        if all(g.done(t) for t in techs): break
    info(g.queue()); st.st=old
if __name__=='__main__' and not globals().get('LIB3'):
    info('start',arms())
    g.say('moved',back(-30,-82,24,-20)+back(-8,-200,20,-186)+back(22,-170,44,-150)+back(24,-147,47,-139))
    shop.make({'laser-turret':8,'small-electric-pole':80},idle=st,limit=240)
    g.say('lasers',g.stock().get('laser-turret')); B=(128,100,172,130)
    for x,y,k in((116,86,2),(128,86,3)):
        guard([(x,y,k)]); g.say(foes(g,B).__len__(),g.stock().get('laser-turret'),g.lua(f"local a,b=0,0 for _,e in pairs(s.find_entities_filtered{{name='laser-turret',position={{{x},{y}}},radius=9}}) do a=a+1 if e.energy>1e5 then b=b+1 end end rcon.print(a..' standing '..b..' charged; enemies '..#s.find_entities_filtered{{force='enemy',type='unit',area={{{{100,70}},{{180,135}}}}}})"))
    sweep(g,B,foes,g.stock,idle=st,k=4,skip=OCC,turns=10,keep=1,reach=23); info(foes(g,B)); g.save('b45a')
    shop.make({'piercing-rounds-magazine':600,'assembling-machine-2':20,'passive-provider-chest':20},idle=st,limit=600); info(arms())
    patch(); g.save('b45')
