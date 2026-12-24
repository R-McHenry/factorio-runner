local s=game.surfaces.nauvis local o={} for _,b in pairs(s.find_entities_filtered{type={'container','logistic-container'}}) do local n=b.get_inventory(1).get_item_count(ARGS.words[1]) if n>0 then o[#o+1]=b.name..' '..math.floor(b.position.x)..','..math.floor(b.position.y)..' '..n end end
for _,n in pairs(game.forces.player.logistic_networks.nauvis) do o[#o+1]='net '..n.network_id..' '..n.get_item_count(ARGS.words[1])..' ports '..#n.cells end
rcon.print(table.concat(o,'\n'))
