-- Fulgora's silo where thirty accumulators stood (centre -46.5,-116.5), its three feed chests and hands south of it.
local s=game.surfaces.fulgora local F="player" local D=defines.direction
local function g(n,x,y,d) return s.create_entity{name="entity-ghost",inner_name=n,position={x,y},direction=d,force=F} end
for i,n in ipairs{"processing-unit","low-density-structure","rocket-fuel"} do local x=-47.5+i local r=g("requester-chest",x,-110.5) if r then r.get_logistic_sections().sections[1].set_slot(1,{value={type="item",name=n,quality="normal",comparator="="},min=20}) end g("fast-inserter",x,-111.5,D.south) end
g("medium-electric-pole",-43.5,-110.5) g("rocket-silo",-46.5,-116.5) rcon.print("asked "..s.count_entities_filtered{name="entity-ghost"})
