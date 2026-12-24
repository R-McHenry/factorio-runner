-- every cell something of ours stands on: x y name (read by the make scripts as the ground that is taken)
local w=ARGS.words local s=game.surfaces.fulgora local o={}
for _,e in pairs(s.find_entities_filtered{force='player',area={{tonumber(w[1]),tonumber(w[2])},{tonumber(w[3]),tonumber(w[4])}}}) do if not e.type:find('robot') and e.type~='spider-leg' and e.type~='spider-vehicle' and e.type~='character' and e.type~='cargo-pod' then local b=e.bounding_box for x=math.floor(b.left_top.x+.1),math.ceil(b.right_bottom.x-.1)-1 do for y=math.floor(b.left_top.y+.1),math.ceil(b.right_bottom.y-.1)-1 do o[#o+1]=x..' '..y..' '..(e.name=='entity-ghost' and e.ghost_name or e.name) end end end end
rcon.print(table.concat(o,'\n'))
