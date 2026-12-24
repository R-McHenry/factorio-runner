-- vaults near a point; "mark" orders the nearest taken apart. ARGS X,Y [mark]
local s = game.surfaces.fulgora local x, y = ARGS.words[1]:match("(-?%d+),(-?%d+)") x, y = tonumber(x), tonumber(y) local v = s.find_entities_filtered{name = "fulgoran-ruin-vault"}
table.sort(v, function(a, b) return (a.position.x - x) ^ 2 + (a.position.y - y) ^ 2 < (b.position.x - x) ^ 2 + (b.position.y - y) ^ 2 end)
for i = 1, math.min(6, #v) do rcon.print(v[i].position.x .. "," .. v[i].position.y .. " marked " .. tostring(v[i].to_be_deconstructed())) end
if ARGS.words[2] == "mark" then v[1].order_deconstruction("player") rcon.print("marked") end
local f = game.forces.player for _, t in ipairs{"recycling", "holmium-processing", "electromagnetic-plant"} do rcon.print(t .. " " .. tostring(f.technologies[t].researched) .. " pre " .. serpent.line((function() local o = {} for k in pairs(f.technologies[t].prerequisites) do o[#o + 1] = k end return o end)())) end
