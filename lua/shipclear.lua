-- step=1: the carbon belt taken down again and a hole left under the chunk hand, so that chunks go overboard; hold limits; step=2: things lying on the floor fetched
local s, h for _, p in pairs(game.forces.player.platforms) do if p.name == "ship" then s = p.surface h = p.hub end end
if ARGS.kv.step == "1" then
  for _, e in pairs(s.find_entities_filtered{type = "transport-belt", area = {{4, 2}, {10, 7}}}) do e.order_deconstruction("player") end
  for _, q in pairs{{4.5, 3.5}, {8.5, 7.5}} do for _, e in pairs(s.find_entities_filtered{type = "inserter", position = q, radius = .4}) do e.order_deconstruction("player") end end
  for _, x in pairs(h.get_logistic_sections().sections) do if x.group == "mags" then x.set_slot(4, {value = {type = "item", name = "carbonic-asteroid-chunk", quality = "normal", comparator = "="}, min = 0, max = 0}) end end
elseif ARGS.kv.step == "tile" then s.get_tile(7, 6).order_deconstruction("player")
else for _, e in pairs(s.find_entities_filtered{type = "item-entity"}) do e.order_deconstruction("player") end end
local i = h.get_inventory(defines.inventory.hub_main)
rcon.print("free " .. i.count_empty_stacks() .. " spider " .. i.get_item_count("spidertron") .. " chunks " .. i.get_item_count("carbonic-asteroid-chunk") .. " mags " .. i.get_item_count("firearm-magazine") .. " carbon " .. i.get_item_count("carbon") .. " tile " .. s.get_tile(7, 6).name)
