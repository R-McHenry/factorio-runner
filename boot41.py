# from b36c: piercing rounds into every gun, idle lasers to the east and south-east, spares for the workshop, then the haul (boot36) goes on
import sys,os
LIB=True; exec(open('boot34.py').read())
LIB2=True; t=open('boot37.py').read(); exec(t[t.index('from lasers'):t.index('st.st=Study')]); exec(t[t.index('def back'):t.index('if not globals')])
st.st=Study(g,['planet-discovery-vulcanus'],('automation','logistic','chemical','space')); st.st()
SWAP=True
def pierce(least=10):
    """guns that hold common rounds get piercing ones: the robot takes the old out as it brings the new"""
    pr=g.stock().get('piercing-rounds-magazine',0)-g.owed().get('piercing-rounds-magazine',0); n=max(0,pr//least)
    return g.lua(f"""local n,k={n},0 for _,e in pairs(s.find_entities_filtered{{name='gun-turret',force=f}}) do if k>=n then break end
local v=e.get_inventory(defines.inventory.turret_ammo) local h=v[1].valid_for_read and v[1].name local c=v.get_item_count()
if ({'true' if SWAP else 'false'} and h~='piercing-rounds-magazine' or c<4) and not s.find_entity('item-request-proxy',e.position) then
 local at={{in_inventory={{{{inventory=defines.inventory.turret_ammo,stack=0,count=h=='piercing-rounds-magazine' and {least}-c or {least}}}}}}}
 local t={{name='item-request-proxy',position=e.position,force=f,target=e,modules={{{{id={{name='piercing-rounds-magazine'}},items=at}}}}}}
 if h and h~='piercing-rounds-magazine' then t.removal_plan={{{{id={{name=h}},items={{in_inventory={{{{inventory=defines.inventory.turret_ammo,stack=0,count=c}}}}}}}}}} end
 s.create_entity(t) k=k+1 end end rcon.print(k)""")
def arms(): return g.lua("local c={} for _,e in pairs(s.find_entities_filtered{name='gun-turret',force=f}) do local v=e.get_inventory(defines.inventory.turret_ammo) local q=v[1].valid_for_read and v[1].name or 'none' c[q]=c[q] or {0,0} c[q][1]=c[q][1]+1 c[q][2]=c[q][2]+v.get_item_count() end rcon.print(serpent.line(c))")
st.rounds=lambda least=10: pierce()
if __name__=='__main__' and not globals().get('LIB3'):
    info('start',arms(),g.stock().get('stone'),g.stock().get('stone-brick'))
    shop.make({'piercing-rounds-magazine':1200},idle=st,limit=900); info('rounds',g.stock().get('piercing-rounds-magazine'),pierce()); g.run(60); st(); info(arms())
    g.say('moved',back(-30,-82,24,-20)+back(-8,-200,20,-186)); g.run(60)
    shop.make({'small-electric-pole':60,'laser-turret':24},idle=st,limit=600)
    guard([(142,74,1),(150,72,1),(126,66,1),(252,42,1),(246,-26,1),(222,48,1),(168,-44,1),(222,-32,1),(170,52,1)])
    shop.make({'assembling-machine-2':20,'passive-provider-chest':20,'gun-turret':25,'piercing-rounds-magazine':500},idle=st,limit=600)
    raise_stage(g,shop,'isle_link',w,st,wait=200) ; g.say(isle_wires(g)); patch(); info(arms()); g.save('b41')
