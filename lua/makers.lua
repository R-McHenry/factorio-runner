-- every assembler's recipe with its place, status and what the net holds of it. ARGS: name parts to look for
local s=game.surfaces[ARGS.kv.on or 'nauvis'] local f=game.forces.player local names={} for k,v in pairs(defines.entity_status) do names[v]=k end
local C={} for _,e in pairs(s.find_entities_filtered{force=f,type={'assembling-machine'}}) do local r=e.get_recipe() local k=(r and r.name or 'none') C[k]=C[k] or {} table.insert(C[k],math.floor(e.position.x)..','..math.floor(e.position.y)..':'..(names[e.status] or '?'):sub(1,9)) end
local K={} for k in pairs(C) do K[#K+1]=k end table.sort(K)
for _,k in pairs(K) do local ok=#ARGS.words==0 for _,w in pairs(ARGS.words) do if k:find(w,1,true) then ok=true end end if ok then rcon.print(k..' x'..#C[k]..' '..table.concat(C[k],' ',1,math.min(4,#C[k]))) end end
