"""Piercing magazines in every gun: robots take the basic ones out and bring piercing, the outer south and west guns first; low guns too.  pierce.py [LIMIT]"""
from cluster import *; from g import *; import sys
def swap(g, limit=60, each=10):
    n=have(g,'piercing-rounds-magazine')[0]; k=min(limit,(n-100)//each)
    if k<=0: return 'no piercing to spare'
    return g.lua(f"""local s=game.surfaces.nauvis local T={{}} for _,t in pairs(s.find_entities_filtered{{name='gun-turret',force='player'}}) do local v=t.get_inventory(1) local st=v[1]
 local old=st.valid_for_read and st.name~='piercing-rounds-magazine' local low=not st.valid_for_read or (st.name=='piercing-rounds-magazine' and st.count<6)
 if (old or low) and not t.item_request_proxy then local p=t.position T[#T+1]={{t=t,old=old and st.count or 0,have=(not old and st.valid_for_read) and st.count or 0,k=(low and 0 or 1000)+math.min(410-p.y,p.x-100,640-p.x,p.y+130)}} end end
 table.sort(T,function(a,b) return a.k<b.k end) local m=0 for i=1,math.min(#T,{k}) do local q=T[i] local a={{name='item-request-proxy',position=q.t.position,force='player',target=q.t,modules={{{{id={{name='piercing-rounds-magazine'}},items={{in_inventory={{{{inventory=1,stack=0,count={each}-q.have}}}}}}}}}}}}
 if q.old>0 then a.removal_plan={{{{id={{name='firearm-magazine'}},items={{in_inventory={{{{inventory=1,stack=0,count=q.old}}}}}}}}}} end s.create_entity(a) m=m+1 end rcon.print('piercing ordered for '..m..' of '..#T)""").strip()
if __name__=='__main__': print(swap(main(),int((sys.argv+[60])[1])))
