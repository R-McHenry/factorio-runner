-- the pipes and machines of a surface by fluid segment: [on=SURFACE]: what each segment holds, its box, the machines on it and its single-ended pipes; a run that should be one and shows as two has a gap
local s=game.surfaces[ARGS.kv.on or "vulcanus"] local seg={}
for _,e in pairs(s.find_entities_filtered{force="player"}) do local ok,n=pcall(function() return e.fluids_count end) if ok and n and n>0 then for i=1,n do
 local _,id=pcall(function() return e.get_fluid_segment_id(i) end) if type(id)=="number" then local b=seg[id] or {n=0,x0=1e9,x1=-1e9,y0=1e9,y1=-1e9,m={}} seg[id]=b b.n=b.n+1 local x,y=e.position.x,e.position.y b.x0=math.min(b.x0,x) b.x1=math.max(b.x1,x) b.y0=math.min(b.y0,y) b.y1=math.max(b.y1,y) b.e=b.e or e
  if not e.name:find("pipe") then b.m[#b.m+1]=e.name.."@"..math.floor(x)..","..math.floor(y) end end end end end
for id,b in pairs(seg) do rcon.print(id.." "..serpent.line(b.e.get_fluid_contents()).." n"..b.n.." x "..math.floor(b.x0)..".."..math.floor(b.x1).." y "..math.floor(b.y0)..".."..math.floor(b.y1).." | "..table.concat(b.m," ")) end
