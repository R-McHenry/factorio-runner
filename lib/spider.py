"""The kit's spidertron: sent by remote, loaded by logistic robots, its ten robots build near it from its trunk."""
from g import *; import json
H="local s=game.surfaces.nauvis local v=s.find_entities_filtered{name='spidertron'}[1] "
def want(g, **req):
    """its request list, whole (empty: nothing; what it holds beyond is taken away when near a network)"""
    t=','.join(f"{{'{k.replace('_','-')}',{n}}}" for k,n in req.items())
    return g.lua(H+f"""local p=v.get_requester_point() p.trash_not_requested=true local c=p.sections_count>0 and p.get_section(1) or p.add_section() for i=1,c.filters_count do c.clear_slot(i) end
for i,r in ipairs{{{t}}} do c.set_slot(i,{{value={{type='item',name=r[1],quality='normal',comparator='='}},min=r[2],max=r[2]}}) end p.enabled=true rcon.print('asks')""").strip()
def go(g, x, y, wait=True):
    g.lua(H+f"v.autopilot_destination={{{x},{y}}}")
    for _ in range(40):
        if not wait: return
        run(g,.1); p=json.loads(g.lua(H+"rcon.print('['..v.position.x..','..v.position.y..','..(v.autopilot_destination and 1 or 0)..','..v.health..']')"))
        if not p[2] or abs(p[0]-x)+abs(p[1]-y)<3: return p
    return p
def trunk(g): return g.lua(H+"local o='' for _,c in pairs(v.get_inventory(defines.inventory.spider_trunk).get_contents()) do o=o..c.name..'='..c.count..' ' end rcon.print(math.floor(v.position.x)..','..math.floor(v.position.y)..' hp '..math.floor(v.health)..' '..o)").strip()
