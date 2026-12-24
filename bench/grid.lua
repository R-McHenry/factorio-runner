-- bench only: the kit's equipment in the deployed spider (the real one keeps its own)
for _, e in pairs(game.surfaces[ARGS.kv.surface].find_entities_filtered{name = "spidertron"}) do for _, n in pairs{"fission-reactor-equipment", "personal-roboport-equipment", "personal-roboport-equipment"} do local q = e.grid.put{name = n} if q then q.energy = q.max_energy end end end rcon.print("grid in")
