-- the richest boxes (a spider's reach, 40 across) of NAME still standing
local ARGS=ARGS or {kv={},words={"iron-stromatolite"}} for _,n in pairs(ARGS.words) do local L=game.surfaces.gleba.find_entities_filtered{name=n} local used={} local o={}
for k=1,10 do local b,bx,by=0,0,0 for i,e in pairs(L) do if not used[i] then for dx=-15,15,15 do for dy=-15,15,15 do local x,y=e.position.x+dx,e.position.y+dy local c=0 for j,q in pairs(L) do if not used[j] and math.abs(q.position.x-x)<20 and math.abs(q.position.y-y)<20 then c=c+1 end end if c>b then b,bx,by=c,x,y end end end end end
 if b>0 then o[#o+1]=b.."@"..math.floor(bx)..","..math.floor(by) for j,q in pairs(L) do if math.abs(q.position.x-bx)<20 and math.abs(q.position.y-by)<20 then used[j]=true end end end end
rcon.print(n.." "..table.concat(o," ")) end
