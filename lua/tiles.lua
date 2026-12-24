-- each tile: ore as hundreds (0-9, + over 900), or a letter for what stands there
local s=game.surfaces.nauvis local o={}
local L={["electric-mining-drill"]="D",["transport-belt"]="B",["underground-belt"]="U",["splitter"]="S",["medium-electric-pole"]="P",["small-electric-pole"]="p",["big-electric-pole"]="P",["steel-furnace"]="F",["stone-furnace"]="f",inserter="i",["fast-inserter"]="i"}
local A={x0=-58,y0=28,x1=-17,y1=58}
for m=1,2 do o[#o+1]=(m==1 and "ore" or "things").." x "..A.x0..".."..A.x1
for y=A.y0,A.y1 do local r=string.format("%3d ",y) for x=A.x0,A.x1 do local c=" "
 if m==1 then local e=s.find_entities_filtered{name="iron-ore",position={x+.5,y+.5},radius=.4}[1] if e then local v=math.floor(e.amount/100) c=v>9 and "+" or tostring(v) elseif s.get_tile(x,y).collides_with("player") then c="~" end
 else for _,e in pairs(s.find_entities_filtered{area={{x+.1,y+.1},{x+.9,y+.9}}}) do if e.type~="resource" and e.type~="logistic-robot" and e.type~="construction-robot" then c=L[e.name] or "?" if e.name=="electric-mining-drill" and e.status~=21 and e.status~=defines.entity_status.no_minable_resources then c="W" end
  if e.name=="transport-belt" then c=({[0]="^",[4]=">",[8]="v",[12]="<"})[e.direction] end end end end
 r=r..c end o[#o+1]=r end end
rcon.print(table.concat(o,"\n"))
