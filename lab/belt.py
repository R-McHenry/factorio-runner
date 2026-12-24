"""What lies on a belt, cell by cell: lab/belt.py x0 y0 x1 y1"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from gm import G
a = sys.argv[1:5]
print(G(".game/main").lua(f"""local S=game.surfaces.nauvis local o={{}} for _,b in pairs(S.find_entities_filtered{{type={{'transport-belt','underground-belt','splitter'}},area={{{{{a[0]},{a[1]}}},{{{a[2]},{a[3]}}}}}}}) do local t={{}} for i=1,b.get_max_transport_line_index() do for _,q in pairs(b.get_transport_line(i).get_contents()) do t[q.name]=(t[q.name] or 0)+q.count end end o[#o+1]=string.format('%s %.1f,%.1f d%d %s',b.type:sub(1,3),b.position.x,b.position.y,b.direction,serpent.line(t)) end for _,b in pairs(S.find_entities_filtered{{type='entity-ghost',area={{{{{a[0]},{a[1]}}},{{{a[2]},{a[3]}}}}}}}) do o[#o+1]='GHOST '..b.ghost_name..' '..b.position.x..','..b.position.y end rcon.print(table.concat(o,'\\n'))"""))
