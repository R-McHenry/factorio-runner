-- bench: ARGS planet radius(chunks): makes the ground and lists ore patches, territories, vents, landing
local P,R=ARGS.words[1],tonumber(ARGS.words[2]) local pl=game.planets[P] local s=pl.surface or pl.create_surface()
s.request_to_generate_chunks({0,0},R) s.force_generate_chunk_requests()
local seen={} for _,e in pairs(s.find_entities_filtered{type='resource'}) do local k=e.name..':'..math.floor(e.position.x/32)..':'..math.floor(e.position.y/32) local q=seen[k] or {n=0,a=0,name=e.name,x=0,y=0} q.n=q.n+1 q.a=q.a+e.amount q.x=q.x+e.position.x q.y=q.y+e.position.y seen[k]=q end
local o={} for _,q in pairs(seen) do o[#o+1]=string.format('%s %d,%d n%d %dk',q.name,q.x/q.n,q.y/q.n,q.n,q.a/1000) end table.sort(o) rcon.print(table.concat(o,'\n'))
local t={} for _,z in pairs(s.get_territories and s.get_territories() or {}) do local ch=z.get_chunks() local xs,ys,n=0,0,0 for _,c in pairs(ch) do xs=xs+c.x*32+16 ys=ys+c.y*32+16 n=n+1 end local u=z.get_segmented_units() local un={} for _,k in pairs(u) do un[#un+1]=k.prototype.name end t[#t+1]=string.format('territory %d,%d chunks %d %s',xs/n,ys/n,n,table.concat(un,',')) end rcon.print(table.concat(t,'\n'))
