local s=game.forces.player.get_item_production_statistics('nauvis') local o={} for _,n in pairs(ARGS.words) do o[#o+1]=n..' '..s.get_input_count(n) end rcon.print(table.concat(o,'  '))
