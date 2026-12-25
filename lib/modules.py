"""Robots put modules in machines that have free slots: modules.py MODULE RECIPE|lab|ORE (drills on it) [N machines]"""
from cluster import *; from g import *; import sys
def put(g, mod, what, n=99):
    return g.lua("""local s=game.surfaces.nauvis local h=0 for _,w in pairs(game.forces.player.logistic_networks.nauvis) do h=h+w.get_item_count('%s') end local m=0
 for _,e in pairs(s.find_entities_filtered{type={'assembling-machine','lab','furnace','chemical-plant','mining-drill'},area={{-140,-300},{640,400}}}) do local r=e.type~='lab' and e.type~='mining-drill' and e.get_recipe() or e.type=='mining-drill' and e.mining_target if (e.name=='%s' or r and r.name=='%s') and m<%d and not e.item_request_proxy then
 local v=e.get_module_inventory() local L={} for i=1,#v do if not v[i].valid_for_read and h>0 then L[#L+1]={inventory=e.type=='lab' and defines.inventory.lab_modules or e.type=='mining-drill' and defines.inventory.mining_drill_modules or defines.inventory.crafter_modules,stack=i-1,count=1} h=h-1 end end
 if #L>0 then s.create_entity{name='item-request-proxy',position=e.position,force='player',target=e,modules={{id={name='%s'},items={in_inventory=L}}}} m=m+1 end end end rcon.print('%s: '..m..' %s, '..h..' left')"""%(mod,what,what,n,mod,mod,what)).strip()
if __name__=='__main__': print(put(main(),sys.argv[1],sys.argv[2],*map(int,sys.argv[3:4])))
