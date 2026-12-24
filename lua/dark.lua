-- why no power: boilers, engines, accumulators, reactor, coal on belts near the station, spidertron stock
local s=game.surfaces.nauvis local o={}
local function p(...) o[#o+1]=table.concat({...}," ") end
for _,b in pairs(s.find_entities_filtered{name={"boiler","nuclear-reactor"}}) do local f=b.get_inventory(defines.inventory.fuel) p(b.name,b.position.x,b.position.y,"fuel",f and f.get_item_count() or 0,"T",math.floor(b.temperature or 0)) end
local acc,n=0,0 for _,a in pairs(s.find_entities_filtered{type="accumulator"}) do acc=acc+a.energy n=n+1 end p("acc",n,acc/1e6,"MJ")
for _,d in pairs(s.find_entities_filtered{name="electric-mining-drill",area={{95,-45},{145,20}}}) do p("drill",d.position.x,d.position.y,d.status) end
local c=0 for _,b in pairs(s.find_entities_filtered{type="transport-belt",area={{95,-45},{145,20}}}) do c=c+b.get_item_count("coal") end p("coal on belts",c)
for _,i in pairs(s.find_entities_filtered{type="inserter",area={{100,-32},{140,4}}}) do p("hand",i.name,i.position.x,i.position.y,"dir",i.direction,"st",i.status,"hold",i.held_stack.valid_for_read and i.held_stack.name or "-") end
for _,v in pairs(s.find_entities_filtered{name="spidertron"}) do p("spider",v.position.x,v.position.y,serpent.line(v.get_inventory(defines.inventory.spider_trunk).get_contents()):sub(1,900)) for _,q in pairs(v.grid.equipment) do p(q.name) end end
rcon.print(table.concat(o,"\n"))
