"""The city labs have no belt for military packs: robots hand them out, N to every lab that has fewer than 2 (as a player drops an item ghost in a lab's slot)."""
import sys
from ammo import *
def deal(g, n=14, item='military-science-pack', slot=2, low=2):
    t=json.loads(g.lua("""local s=game.surfaces.nauvis local o={} local h=0 for _,w in pairs(game.forces.player.logistic_networks.nauvis or {}) do h=h+w.get_item_count('%s') end
 for _,e in pairs(s.find_entities_filtered{name='lab',area={{200,200},{420,300}}}) do local k=e.get_inventory(defines.inventory.lab_input).get_item_count('%s') if k<%d and not e.item_request_proxy and h>=%d then h=h-%d o[#o+1]={e.position.x,e.position.y} end end rcon.print(helpers.table_to_json{o=o,i=defines.inventory.lab_input,h=h})"""%(item,item,low,n,n)))
    if not t['o']: return f"labs need no {item}, {t['h']} in stock"
    L=Layout()
    for x,y in t['o']: L.add('lab',x,y,0,3,3,items=[dict(id=dict(name=item),items=dict(in_inventory=[dict(inventory=t['i'],stack=slot,count=n)]))])
    return f"{len(t['o'])} labs ask for {n} {item}: "+L.paste(g)
if __name__=='__main__':
    g=main(); print(deal(g)); print(deal(g,8,'space-science-pack',6,3))
