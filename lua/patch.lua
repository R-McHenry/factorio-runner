-- ore fields near a place: ARGS PLANET X Y R
local w=ARGS.words local s=game.surfaces[w[1]] local x,y,r=tonumber(w[2]),tonumber(w[3]),tonumber(w[4]) local c={}
for _,e in pairs(s.find_entities_filtered{type='resource',area={{x-r,y-r},{x+r,y+r}}}) do local k=e.name..' '..math.floor(e.position.x/40)*40 ..','..math.floor(e.position.y/40)*40 local q=c[k] or {0,0,1e9,1e9,-1e9,-1e9} q[1]=q[1]+1 q[2]=q[2]+e.amount q[3]=math.min(q[3],e.position.x) q[4]=math.min(q[4],e.position.y) q[5]=math.max(q[5],e.position.x) q[6]=math.max(q[6],e.position.y) c[k]=q end
for k,q in pairs(c) do rcon.print(k..' cells '..q[1]..' amount '..math.floor(q[2]/1000)..'k box '..math.floor(q[3])..','..math.floor(q[4])..' '..math.floor(q[5])..','..math.floor(q[6])) end
