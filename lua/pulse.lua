-- one line for a timeline: chambers' crafts and fuel, eggs, what the ring lacks
local s=game.surfaces.gleba local r="" for _,q in pairs(s.find_entities_filtered{name={"biochamber","agricultural-tower"}}) do local c=q.name=="biochamber" and q.get_recipe() r=r..(c and c.name:sub(1,9) or "tower").."="..(c and q.products_finished or 0)..(q.name=="biochamber" and "/f"..q.get_fuel_inventory().get_item_count() or "").." " end
local n=s.find_logistic_network_by_position({70,100},"player") local function c(i) return i:sub(1,9).."="..n.get_item_count(i) end
rcon.print(r.."| "..c"jellynut".." "..c"yumako".." "..c"spoilage".." "..c"iron-ore".." "..c"iron-plate".." "..c"pentapod-egg".." "..c"bioflux".." "..c"steel-plate".." ls "..n.available_logistic_robots.."/"..n.available_construction_robots)
