-- TEST BENCH ONLY: goods into a spider's trunk on Fulgora, free. ARGS x ITEM:N
local u = game.surfaces.fulgora.find_entities_filtered{name = "spidertron"}[1] for _, w in ipairs(ARGS.words) do local k, c = w:match("^(%S+):(%d+)$") if k then rcon.print(k .. " " .. u.get_inventory(defines.inventory.spider_trunk).insert{name = k, count = tonumber(c)}) end end
