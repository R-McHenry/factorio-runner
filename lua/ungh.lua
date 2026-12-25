-- takes ghosts of one name away: on= name= [keep=x,y]
local n=0 for _,g in pairs(game.surfaces[ARGS.kv.on].find_entities_filtered{name="entity-ghost",ghost_name=ARGS.kv.name}) do if (math.floor(g.position.x)..","..math.floor(g.position.y))~=ARGS.kv.keep then g.destroy() n=n+1 end end rcon.print("gone "..n)
