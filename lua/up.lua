-- the silo at x,y on SURFACE sends its rocket to platform NAME, but only while the spidertron sits in it
local k=ARGS.kv local s=game.surfaces[k.surface] local silo=s.find_entities_filtered{name='rocket-silo',position={k.x+0,k.y+0},radius=6}[1] if not silo then rcon.print('no silo') return end
local inv=silo.get_inventory(defines.inventory.rocket_silo_attached_cargo_unit) if not inv or inv.get_item_count('spidertron')<1 then rcon.print('no spidertron in the rocket') return end
for _,p in pairs(game.forces.player.platforms) do if p.name==k.platform and p.hub then rcon.print(tostring(silo.launch_rocket({type=defines.cargo_destination.station,station=p.hub}))) end end
