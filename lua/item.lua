-- where one item lies along a ring, ten belts a figure, and where its makers and eaters stand and what they do. ARGS x,y item
local s = game.surfaces.nauvis local names = {} for k, v in pairs(defines.entity_status) do names[v] = k end
local x, y = ARGS.words[#ARGS.words - 1]:match("(-?%d+),(-?%d+)") local it = ARGS.words[#ARGS.words]
local e = s.find_entities_filtered{area = {{tonumber(x), tonumber(y)}, {tonumber(x) + 1, tonumber(y) + 1}}, type = "transport-belt"}[1]
local b, seen, i, n, at = e, {}, 0, 0, {}
local ms = s.find_entities_filtered{force = "player", type = {"assembling-machine", "furnace"}}
local use, hit = {}, {}
for _, m in pairs(ms) do local r = m.get_recipe() or (m.type == "furnace" and m.previous_recipe and m.previous_recipe.name) if r then r = type(r) == "string" and prototypes.recipe[r] or r
  for _, q in pairs(r.ingredients) do if q.name == it then use[m.unit_number] = {m, "eats " .. r.name} end end for _, q in pairs(r.products) do if q.name == it then use[m.unit_number] = {m, "makes"} end end end end
local line = {}
while b and not seen[b.unit_number] do seen[b.unit_number] = true i = i + 1
  n = n + b.get_transport_line(1).get_item_count(it) + b.get_transport_line(2).get_item_count(it)
  for k, u in pairs(use) do local p = u[1].position if not hit[k] and math.abs(p.x - b.position.x) < 3.6 and math.abs(p.y - b.position.y) < 3.6 then hit[k] = true line[#line + 1] = (u[2] .. ":" .. (names[u[1].status] or "?")):gsub("item_ingredient_shortage", "LACKS"):gsub("full_output", "full") end end
  if i % 10 == 0 then rcon.print(string.format("%d %d,%d: %d  %s", i, b.position.x, b.position.y, n, table.concat(line, ", "))) line = {} n = 0 end
  b = b.belt_neighbours.outputs[1] end
