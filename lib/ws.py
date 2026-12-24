"""what every assembling machine of the seed base does: place, recipe, status, what its products number"""
from g import *
def ws(g): return g.lua("""local N={} for k,v in pairs(defines.entity_status) do N[v]=k end for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type={'assembling-machine','chemical-plant'},force='player',area={{-80,-80},{100,100}}}) do local r=e.get_recipe() local o=r and #e.get_output_inventory()>0 and e.get_output_inventory()[1].valid_for_read and e.get_output_inventory()[1].count or 0
 local m='' if r and N[e.status]=='item_ingredient_shortage' then local v=e.get_inventory(defines.inventory.crafter_input) for _,i in pairs(r.ingredients) do if i.type=='item' and v.get_item_count(i.name)<i.amount then m=m..' -'..i.name end end end
 rcon.print(math.floor(e.position.x)..','..math.floor(e.position.y)..' '..(r and r.name or '-')..' '..(N[e.status] or '?')..' out '..o..m) end""")
if __name__ == '__main__': print(ws(main()))
