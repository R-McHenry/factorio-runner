-- second-tier assemblers and speed modules, given out from what the networks hold, the most wanted machine first.
-- `game --file up23.lua`, called by the plan every few seconds. It keeps no state; it only orders what a player orders
-- (an upgrade mark, an item request): the robots carry real items or nothing happens.
-- keep=N : second-tier assemblers left in the chest; mk1=N : no upgrade while the assemblers' own ghosts want more first-tier ones than are held
local s, f = game.surfaces.nauvis, game.forces.player
local kv = ARGS and ARGS.kv or {} local keep = tonumber(kv.keep or 0)
local UP = {["iron-gear-wheel"]=1.95, ["advanced-circuit"]=2, ["chemical-science-pack"]=3, ["assembling-machine-1"]=1.5, ["assembling-machine-2"]=1.6, ["engine-unit"]=2.5, ["electronic-circuit"]=5.5, ["copper-cable"]=5.6, ["automation-science-pack"]=0.9, ["logistic-science-pack"]=1.0, ["inserter"]=1.2, ["transport-belt"]=1.3}
local MO = {["crude"]=1, ["iron-ore"]=2.1, ["advanced-circuit"]=2, ["chemical-science-pack"]=3, ["processing-unit"]=2.5, ["rocket-silo"]=2.4, ["rocket-part"]=0.5, ["electric-engine-unit"]=4, ["low-density-structure"]=4.5, ["space-platform-foundation"]=4.6, ["space-platform-starter-pack"]=0.6, ["rocket-fuel"]=2.7, ["solid-fuel-from-light-oil"]=2.6, ["concrete"]=2.6, ["automation-science-pack"]=6, ["engine-unit"]=2.45, ["electronic-circuit"]=6.5, ["lab"]=8, ["sulfuric-acid"]=9, ["plastic-bar"]=3.5}
local function stock(n) local t = 0 for _, net in pairs(f.logistic_networks.nauvis or {}) do t = t + net.get_item_count(n) end return t end
local gh = {} for _, g in pairs(s.find_entities_filtered{type = "entity-ghost", force = f}) do gh[g.ghost_name] = (gh[g.ghost_name] or 0) + 1 end
local free = stock("assembling-machine-2") - (gh["assembling-machine-2"] or 0) - keep
local todo = {}
for _, e in pairs(s.find_entities_filtered{name = "assembling-machine-1", force = f}) do
  if e.to_be_upgraded() then free = free - 1 else
    local r = e.get_recipe() local p = r and UP[r.name] if p and p > 5 and r.name ~= "engine-unit" and e.position.y > 30 then p = 0.95 end      -- the green line's own circuits and cable
    if p then todo[#todo + 1] = {p, e.position.x + e.position.y * 1e-3, e} end
  end
end
table.sort(todo, function(a, b) if a[1] ~= b[1] then return a[1] < b[1] end return a[2] < b[2] end)
local u = 0
local short = (gh["assembling-machine-1"] or 0) > stock("assembling-machine-1")      -- first-tier ones are wanted elsewhere: only the mall's own benches go up
for _, t in ipairs(todo) do if free <= 0 or (short and t[1] >= 2) then break end if t[3].order_upgrade{target = "assembling-machine-2", force = f} then free = free - 1 u = u + 1 end end
-- modules
local asked = {} local mfree = stock("speed-module")
for _, p in pairs(s.find_entities_filtered{type = "item-request-proxy", force = f}) do if p.proxy_target then asked[p.proxy_target.unit_number] = true for _, i in pairs(p.item_requests) do if i.name == "speed-module" then mfree = mfree - i.count end end end end
local m = {}
for _, e in pairs(s.find_entities_filtered{type = {"assembling-machine", "mining-drill", "rocket-silo", "lab", "chemical-plant"}, force = f}) do
  local inv = e.get_module_inventory()
  if inv and #inv > 0 and not asked[e.unit_number] and not e.to_be_upgraded() then
    local k if e.name == "pumpjack" then k = "crude" elseif e.type == "lab" then k = "lab" elseif e.type == "mining-drill" then if e.mining_target and e.mining_target.name == "iron-ore" and #s.find_entities_filtered{name = "iron-ore", position = e.position, radius = 2.4} >= 14 then k = "iron-ore" end else local r = e.get_recipe() k = r and r.name end
    if k and MO[k] then local at = {} for i = 1, #inv do if not inv[i].valid_for_read then at[#at + 1] = i - 1 end end
      if #at > 0 then m[#m + 1] = {MO[k], e.position.x + e.position.y * 1e-3, e, at, inv.index} end end
  end
end
-- four modules wait for the silo while its study runs
local silo = f.technologies["rocket-silo"] local wait = silo.researched == false and f.current_research and f.current_research.name == "rocket-silo" or silo.researched
if wait then local has = false for _, e in pairs(s.find_entities_filtered{name = "rocket-silo", force = f}) do has = true end if not has then mfree = mfree - 4 end end
table.sort(m, function(a, b) if a[1] ~= b[1] then return a[1] < b[1] end return a[2] < b[2] end)
local g = 0
for _, t in ipairs(m) do if mfree < #t[4] then break end
  local at = {} for _, i in ipairs(t[4]) do at[#at + 1] = {inventory = t[5], stack = i, count = 1} end
  s.create_entity{name = "item-request-proxy", position = t[3].position, force = f, target = t[3], modules = {{id = {name = "speed-module"}, items = {in_inventory = at}}}}
  mfree = mfree - #at g = g + #at
end
rcon.print("upgrades " .. u .. " of " .. #todo .. ", modules " .. g .. " (" .. #m .. " machines want some)")
