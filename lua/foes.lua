-- enemies and nests near at=x,y (r=)
local ARGS=ARGS or {kv={},words={}} local x,y=(ARGS.kv.at or "80,100"):match("([%d-]+),([%d-]+)") local r=tonumber(ARGS.kv.r or 120) local c={} local s=game.surfaces.gleba
for _,q in pairs(s.find_entities_filtered{force="enemy",position={tonumber(x),tonumber(y)},radius=r}) do local k=q.name c[k]=c[k] or {0,""} c[k][1]=c[k][1]+1 if c[k][1]<5 then c[k][2]=c[k][2].." "..math.floor(q.position.x)..","..math.floor(q.position.y) end end
local o="" for k,v in pairs(c) do o=o..k.." "..v[1]..v[2].."; " end rcon.print(o)
