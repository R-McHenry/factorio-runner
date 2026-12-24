"""A workshop's provider chest that is full stops it.  Such a chest is taken up by the robots (what is in it goes to the storage chests) and set down again empty."""
from g import *; from cluster import *; import json
def drain(g, free=4, m=2):
    t=json.loads(g.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='passive-provider-chest'}) do local p=e.position if p.x>-22 and p.x<16 and p.y>18 and p.y<58 or p.x>158 and p.x<212 and p.y>46 and p.y<76 then local i=e.get_inventory(1) if i.count_empty_stacks()<%d and e.order_deconstruction('player') then o[#o+1]={e.position.x,e.position.y} end end end rcon.print(#o>0 and helpers.table_to_json(o) or '[]')"%free))
    if not t: return 'chests have room'
    for k in range(12):
        run(g,m/2,stop=False); L=Layout(); n=0
        for x,y in t:
            if g.lua("rcon.print(#game.surfaces.nauvis.find_entities_filtered{position={%s,%s},radius=.4,name={'passive-provider-chest','entity-ghost'}})"%(x,y)).strip()=='0': L.at('passive-provider-chest',int(x//1),int(y//1)); n+=1
        if n: L.paste(g)
        if n==0 and k and '0'==g.lua("local n=0 for _,p in pairs(helpers.json_to_table('%s')) do for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{position=p,radius=.4,name='passive-provider-chest'}) do if e.to_be_deconstructed() then n=n+1 end end end rcon.print(n)"%json.dumps(t)).strip(): break
    return f'{len(t)} chests emptied'
if __name__=='__main__': print(drain(main()))
