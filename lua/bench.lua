-- TEST BENCH ONLY, never in the real run: a free platform over Nauvis with every study known and a full hub. ARGS name=P techs=all
local f = game.forces.player
if ARGS.kv.techs == "all" then f.research_all_technologies() end
local p = f.create_space_platform{name = ARGS.kv.name, planet = "nauvis", starter_pack = "space-platform-starter-pack"}
p.apply_starter_pack() p.paused = false
for _, w in ipairs(ARGS.words) do local n, c = w:match("^(%S+):(%d+)$") if n then p.hub.insert{name = n, count = tonumber(c)} end end
rcon.print(p.surface.name .. " floor " .. p.surface.count_tiles_filtered{name = "space-platform-foundation"} .. " hub at " .. serpent.line(p.hub.position))
