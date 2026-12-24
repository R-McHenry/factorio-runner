-- the priority grid: poles of the coal field (H) and of the coal station (N). Lists what would fall off the base were they cut; `do=1` cuts.
local s=game.surfaces.nauvis local C=defines.wire_connector_id.pole_copper
local H={} for w in (ARGS.kv.h or ""):gmatch("[^;]+") do local x,y=w:match("([^,]+),([^,]+)") H[#H+1]={tonumber(x),tonumber(y)} end
local function pri(e) local x,y=e.position.x,e.position.y if x>=97.6 and x<=140 and y>=-36.5 and y<=2 then return true end for _,q in ipairs(H) do if math.abs(x-q[1])<.6 and math.abs(y-q[2])<.6 then return true end end return false end
local P=s.find_entities_filtered{type={"electric-pole"}} local o={}
local function con(e) return e.get_wire_connector(C,true) end
local cut={}
for _,e in pairs(P) do if pri(e) then for _,c in pairs(con(e).connections) do local t=c.target.owner if not pri(t) then cut[#cut+1]={con(e),c.target} o[#o+1]=string.format("cut %g,%g - %g,%g",e.position.x,e.position.y,t.position.x,t.position.y) end end end end
local seen={} local comps={}
for _,e in pairs(P) do if not seen[e.unit_number] then local list,todo={}, {e} seen[e.unit_number]=true while #todo>0 do local a=table.remove(todo) list[#list+1]=a for _,c in pairs(con(a).connections) do local t=c.target.owner if t.type=="electric-pole" and pri(t)==pri(a) and not seen[t.unit_number] then seen[t.unit_number]=true todo[#todo+1]=t end end end comps[#comps+1]=list end end
for _,l in ipairs(comps) do local e=l[1] o[#o+1]=string.format("net of %d poles at %g,%g %s",#l,e.position.x,e.position.y,pri(e) and "PRI" or "base") end
if ARGS.kv["do"] then for _,c in ipairs(cut) do c[1].disconnect_from(c[2]) end o[#o+1]=#cut.." cut" end
for _,q in ipairs(H) do local x,y=q[1],q[2] local k={} for _,m in pairs(s.find_entities_filtered{force="player",area={{x-3.5,y-3.5},{x+3.5,y+3.5}}}) do if m.prototype.electric_energy_source_prototype then k[m.name]=(k[m.name] or 0)+1 end end o[#o+1]=x..","..y.." "..serpent.line(k) end
rcon.print(table.concat(o,"\n"))
if ARGS.kv.near then local r={} for i,l in ipairs(comps) do for j,m in ipairs(comps) do if i<j and not pri(l[1]) and not pri(m[1]) then local b,ba,bb=1e9 for _,a in ipairs(l) do for _,c in ipairs(m) do local d=((a.position.x-c.position.x)^2+(a.position.y-c.position.y)^2)^.5 if d<b then b,ba,bb=d,a,c end end end r[#r+1]=string.format("%d-%d %.1f %s %g,%g %s %g,%g",i,j,b,ba.name,ba.position.x,ba.position.y,bb.name,bb.position.x,bb.position.y) end end end rcon.print(table.concat(r,"\n")) end
