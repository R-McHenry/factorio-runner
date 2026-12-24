-- the floor of Wren (written by make_s20.py): ARGS surface=platform-N
local s, n = (ARGS.kv.name and (function() for _,p in pairs(game.forces.player.platforms) do if p.name==ARGS.kv.name then return p.surface end end end)() or game.surfaces[ARGS.kv.surface]), 0
for _, c in ipairs{{5,-4},{5,-3},{5,-2},{5,-1},{6,-4},{6,-3},{6,-2},{6,-1},{7,-4},{7,-3},{7,-2},{7,-1}} do if s.get_tile(c[1], c[2]).name == 'empty-space' then s.create_entity{name='tile-ghost', inner_name='space-platform-foundation', position={c[1]+0.5, c[2]+0.5}, force='player'} n = n + 1 end end
rcon.print(n .. ' floor ghosts')
