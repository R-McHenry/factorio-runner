-- TEST BENCH ONLY, never in the real run: a free platform over Nauvis with every study known and a full hub. ARGS name=P techs=all
local f = game.forces.player
if ARGS.kv.techs == "all" then f.research_all_technologies() end
-- dmg=N: the gun studies above level N are taken back
if ARGS.kv.dmg then for n = 9, tonumber(ARGS.kv.dmg) + 1, -1 do for _, k in pairs{"physical-projectile-damage-", "weapon-shooting-speed-"} do local t = f.technologies[k .. n] if t then t.researched = false end end end
  rcon.print("bullet damage +" .. f.get_ammo_damage_modifier("bullet") .. " speed +" .. f.get_gun_speed_modifier("bullet") .. " turret +" .. f.get_turret_attack_modifier("gun-turret")) end
local p = f.create_space_platform{name = ARGS.kv.name, planet = "nauvis", starter_pack = "space-platform-starter-pack"}
p.apply_starter_pack() p.paused = false
for _, w in ipairs(ARGS.words) do local n, c = w:match("^(%S+):(%d+)$") if n then p.hub.insert{name = n, count = tonumber(c)} end end
rcon.print(p.surface.name .. " floor " .. p.surface.count_tiles_filtered{name = "space-platform-foundation"} .. " hub at " .. serpent.line(p.hub.position))
