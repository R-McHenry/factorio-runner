-- bench only: the closest pair of natural yumako and jellynut ground of each seed A..B (R=9 chunks), with nests and stone near
local R=9 local W=R*32
for seed=tonumber(ARGS.words[1]),tonumber(ARGS.words[2]) do
local g=game.surfaces.gleba.map_gen_settings g.seed=seed local s=game.create_surface("t"..seed,g)
for x=-R,R-1 do for y=-R,R-1 do s.request_to_generate_chunks({x*32+16,y*32+16},0) end end s.force_generate_chunk_requests()
local A={{-W,-W},{W,W}}
local function cl(n,min) local z={} for _,p in pairs(s.find_tiles_filtered{name=n,area=A}) do p=p.position local a,b=math.floor(p.x/16),math.floor(p.y/16)
  for i=a-1,a+1 do for j=b-1,b+1 do local k=i..","..j local q=z[k] or {x=i*16+8,y=j*16+8,n=0} z[k]=q q.n=q.n+1 end end end
 local b={} for _,v in pairs(z) do if v.n>=min then b[#b+1]=v end end return b end
local Y,J=cl("natural-yumako-soil",250),cl("natural-jellynut-soil",180) local best
for _,y in pairs(Y) do for _,j in pairs(J) do local d=math.max(math.abs(y.x-j.x),math.abs(y.y-j.y)) if not best or d<best.d or (d==best.d and y.n+j.n>best.y.n+best.j.n) then best={d=d,y=y,j=j} end end end
if best then local mx,my=(best.y.x+best.j.x)/2,(best.y.y+best.j.y)/2
 local st=0 for _,e in pairs(s.find_entities_filtered{name="stone",position={mx,my},radius=150}) do st=st+e.amount end
 local ne,nd=0,999 for _,e in pairs(s.find_entities_filtered{type="unit-spawner",area=A}) do local d=math.sqrt((e.position.x-mx)^2+(e.position.y-my)^2) if d<150 then ne=ne+1 end nd=math.min(nd,d) end
 rcon.print(string.format("%d d=%d y=%d,%d(%d) j=%d,%d(%d) stone150=%d nests150=%d nearest=%d iron=%d copper=%d",seed,best.d,best.y.x,best.y.y,best.y.n,best.j.x,best.j.y,best.j.n,st,ne,nd,
 s.count_entities_filtered{name="iron-stromatolite",position={mx,my},radius=120},s.count_entities_filtered{name="copper-stromatolite",position={mx,my},radius=120})) end
game.delete_surface(s) end
