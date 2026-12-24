-- name=PLATFORM: the ready rocket flies with what robots laid into it, to that platform's hub; never more than a rocket lifts (1,000 kg)
local s=game.surfaces.gleba local e=s.find_entities_filtered{name="rocket-silo"}[1] local h for _,p in pairs(game.forces.player.platforms) do if p.name==ARGS.kv.name then h=p.hub end end
if not h then rcon.print("no hub") return end if e.rocket_silo_status~=defines.rocket_silo_status.rocket_ready then rcon.print("not ready") return end
for _,q in pairs(s.find_entities_filtered{name="item-request-proxy",position=e.position,radius=5}) do if q.proxy_target==e then rcon.print("still loading") return end end
local v=e.get_inventory(defines.inventory.rocket_silo_attached_cargo_unit) local w,r=0,"" for _,c in pairs(v.get_contents()) do w=w+prototypes.item[c.name].weight*c.count/1000 r=r.." "..c.name.."="..c.count end
if w==0 or w>1000 then rcon.print("refused: "..w.." kg"..r) return end
rcon.print("launched "..tostring(e.launch_rocket{type=defines.cargo_destination.station,station=h}).." "..w.." kg"..r)
