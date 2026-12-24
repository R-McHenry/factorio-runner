from cluster import *; from g import *
import json
g=main(); D=json.load(open('challenge/defence.json')); K={(d[0],d[1],d[2]) for d in D}
n=json.loads(g.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='entity-ghost',area={{110,-125},{650,430}}}) do local n=e.ghost_name if n=='pipe' or n=='pipe-to-ground' or n=='flamethrower-turret' or n=='gun-turret' then o[#o+1]={n,e.position.x,e.position.y,e.direction} end end rcon.print(#o>0 and helpers.table_to_json(o) or '[]')"))
a=[[*d,-7600 if d[0]!='gun-turret' else -6900] for d in n if (d[0],d[1],d[2]) not in K]; D+=a; D.sort(key=lambda d:d[4]); json.dump(D,open('challenge/defence.json','w')); print('added',len(a))
