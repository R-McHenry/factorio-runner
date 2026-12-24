-- step 2: order them back, the collector for carbonic chunks, the belt running up to the carbon crushers
local p for _,q in pairs(game.forces.player.platforms) do p=q end local s=p.surface local h=p.hub.position local D=defines.direction local o={}
local function g(name,x,y,d,q,k) local e=s.create_entity{name="entity-ghost",inner_name=name,position={h.x+x,h.y+y},direction=d,force=p.force,quality=q} o[#o+1]=name..(e and " ordered" or " refused") return e end
local c=g("asteroid-collector",-22.5,1.5,D.west,"legendary") if c then c.set_filter(1,"carbonic-asteroid-chunk") end
g("stack-inserter",-20.5,1.5,D.west,"legendary") g("turbo-transport-belt",-19.5,1.5,D.north) g("turbo-transport-belt",-19.5,.5,D.north) rcon.print(table.concat(o,", "))
