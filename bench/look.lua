-- one line a hull: where it is, what is left of it, rounds spent
for _,p in pairs(game.forces.player.platforms) do local s=p.surface if not (s and p.hub) then rcon.print(p.name.." LOST") else
 local st=game.forces.player.get_item_production_statistics(s) local n={} for _,e in pairs(s.find_entities_filtered{type="asteroid"}) do local k=e.name:match("^%a+") n[k]=(n[k] or 0)+1 end
 local function c(x) return s.count_entities_filtered{name=x} end
 rcon.print(p.name..string.format(" t %d d %.4f v %.0f tiles %d rail %d gun %d las %d thr %d hub %d rounds %d mag %d ",game.tick,p.distance or -1,p.speed*60,s.count_tiles_filtered{name="space-platform-foundation"},c"railgun-turret",c"gun-turret",c"laser-turret",c"thruster",p.hub.health,st.get_output_count("railgun-ammo"),st.get_output_count("piercing-rounds-magazine"))..serpent.line(n)) end end
