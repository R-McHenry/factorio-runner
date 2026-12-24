-- a player's changes in flight: the upper metal collector takes carbonic chunks, its belt runs up to the carbon crushers
local p for _,q in pairs(game.forces.player.platforms) do p=q end local s=p.surface local h=p.hub.position local o={}
for _,e in pairs(s.find_entities_filtered{name="asteroid-collector"}) do if math.abs(e.position.y-h.y-1.5)<0.6 then for i=1,e.filter_slot_count or 5 do e.set_filter(i,i==1 and "carbonic-asteroid-chunk" or nil) end o[#o+1]="filter set" end end
local b=s.find_entities_filtered{type="transport-belt",position={h.x-19.5,h.y+1.5}}[1] if b then b.direction=defines.direction.north o[#o+1]="belt turned" end
local g=s.create_entity{name="entity-ghost",inner_name="turbo-transport-belt",position={h.x-19.5,h.y+.5},direction=defines.direction.north,force=p.force} o[#o+1]=g and "belt ordered" or "refused"
rcon.print(table.concat(o,", "))
