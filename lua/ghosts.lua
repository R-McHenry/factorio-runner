-- every ghost of a surface with its place: on=
local o={} for _,e in pairs(game.surfaces[ARGS.kv.on].find_entities_filtered{name="entity-ghost",force="player"}) do o[#o+1]=e.ghost_name.."@"..e.position.x..","..e.position.y end table.sort(o) rcon.print(table.concat(o," "))
