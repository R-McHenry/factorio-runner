local s=game.surfaces[1] local a=s.find_entities_filtered{name="rocket-silo"}[1] local o={}
for i=1,10 do local v=a.get_inventory(i) if v and #v.get_contents()>0 then o[#o+1]="inv"..i..serpent.line(v.get_contents()) end end
local N={} for k,v in pairs(defines.entity_status) do N[v]=k end
rcon.print(game.tick.." "..N[a.status].." rst "..a.rocket_silo_status.." parts "..a.rocket_parts.." launched "..game.forces.player.rockets_launched.." "..table.concat(o," "))
for _,p in pairs(s.find_entities_filtered{name={"cargo-landing-pad","item-on-ground","cargo-pod","steel-chest"}}) do local c="" for i=1,10 do local v=p.get_inventory(i) if v then c=c.." "..i..serpent.line(v.get_contents()) end end rcon.print(p.name..c) end
