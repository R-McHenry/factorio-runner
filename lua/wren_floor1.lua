-- the floor of Wren (written by make_s20.py): ARGS surface=platform-N
local s, n = (ARGS.kv.name and (function() for _,p in pairs(game.forces.player.platforms) do if p.name==ARGS.kv.name then return p.surface end end end)() or game.surfaces[ARGS.kv.surface]), 0
for _, c in ipairs{{-7,-1},{-7,0},{-6,-1},{-6,0},{3,-7},{3,-6},{4,-7},{4,-6},{5,-8},{5,-7},{5,-6},{5,-1},{5,0},{6,-8},{6,-7},{6,-6},{6,-1},{6,0},{7,-8},{7,-7},{7,-6},{7,-5}} do if s.get_tile(c[1], c[2]).name == 'empty-space' then s.create_entity{name='tile-ghost', inner_name='space-platform-foundation', position={c[1]+0.5, c[2]+0.5}, force='player'} n = n + 1 end end
rcon.print(n .. ' floor ghosts')
