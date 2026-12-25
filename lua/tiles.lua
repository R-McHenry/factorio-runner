-- a platform's floor drawn by character: # laid, + ordered, X both, o an entity ghost over nothing. ARGS surface
local s=game.surfaces[ARGS.words and ARGS.words[1] or ARGS[1]] local g={} local n,m,d=0,0,0
local function k(x,y) return math.floor(x)..","..math.floor(y) end
for _,t in pairs(s.find_tiles_filtered{name="space-platform-foundation"}) do g[k(t.position.x,t.position.y)]="#" n=n+1 end
for _,e in pairs(s.find_entities_filtered{type="tile-ghost"}) do local q=k(e.position.x,e.position.y) m=m+1 if g[q] then d=d+1 g[q]="X" else g[q]="+" end end
local x1,y1,x2,y2=999,999,-999,-999
for q in pairs(g) do local x,y=q:match("(-?%d+),(-?%d+)") x,y=tonumber(x),tonumber(y) x1=math.min(x1,x) x2=math.max(x2,x) y1=math.min(y1,y) y2=math.max(y2,y) end
rcon.print("laid "..n.." ordered "..m.." double "..d.." box "..x1..","..y1.." "..x2..","..y2)
for y=y1,y2 do local l={} for x=x1,x2 do l[#l+1]=g[x..","..y] or "." end rcon.print(string.format("%4d ",y)..table.concat(l)) end
