-- the floor Ember's engines want beyond what lies (written by make_s18.py): ARGS surface=platform-N
local s, n = game.surfaces[ARGS.kv.surface], 0
for _, c in ipairs{{-7,12},{-7,13},{-7,14},{-6,12},{-6,13},{-6,14},{-5,12},{-5,13},{-5,14},{-4,12},{-3,12},{-2,12},{-2,13},{-2,14},{-2,15},{-2,16},{-1,12},{-1,13},{-1,14},{-1,15},{-1,16},{0,12},{0,13},{0,14},{0,15},{0,16},{1,12},{1,13},{1,14},{1,15},{1,16},{2,12},{3,12},{4,12},{5,4},{5,12},{5,13},{5,14},{6,12},{6,13},{6,14},{7,12},{7,13},{7,14}} do if s.get_tile(c[1], c[2]).name == 'empty-space' then s.create_entity{name='tile-ghost', inner_name='space-platform-foundation', position={c[1]+0.5, c[2]+0.5}, force='player'} n = n + 1 end end
rcon.print(n .. ' floor ghosts')
