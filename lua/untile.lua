-- tile ghosts near X,Y struck out, as a cancelled order would be: ARGS on= x= y= r=
local k=ARGS.kv local n=0 for _,g in pairs(game.surfaces[k.on].find_entities_filtered{name='tile-ghost',position={k.x+0,k.y+0},radius=k.r+0}) do g.destroy() n=n+1 end rcon.print(n..' struck')
