-- bench only: a finer map of a seed, C cells a character: dry share, soils, wrecks of ore
local w=ARGS.words local seed,x0,y0,x1,y1,c=tonumber(w[1]),tonumber(w[2]),tonumber(w[3]),tonumber(w[4]),tonumber(w[5]),tonumber(w[6])
local s=game.surfaces["m"..seed] or game.surfaces.gleba
local function has(q,a) return s.count_entities_filtered{name=q,area=a,limit=1}>0 end
local o={} for y=y0,y1-1,c do local l={} for x=x0,x1-1,c do local a={{x,y},{x+c,y+c}} local ch
 local ts={} for i=0,c-1 do for j=0,c-1 do local n=s.get_tile(x+i,y+j).name local k=n=="gleba-deep-lake" and "~" or n=="natural-yumako-soil" and "Y" or n=="natural-jellynut-soil" and "J" or n=="wetland-yumako" and "y" or n=="wetland-jellynut" and "j" or n:sub(1,7)=="wetland" and "w" or "." ts[k]=(ts[k] or 0)+1 end end
 local b=0 for k,v in pairs(ts) do if v>b then b=v ch=k end end
 if has("stone",a) then ch="S" elseif has("iron-stromatolite",a) then ch="i" elseif has("copper-stromatolite",a) then ch="c" elseif s.count_entities_filtered{type="cliff",area=a,limit=1}>0 then ch="^" elseif ch=="." and s.count_entities_filtered{type={"tree","simple-entity","plant"},area=a,limit=1}>0 then ch="," end
 l[#l+1]=ch end o[#o+1]=string.format("%5d ",y)..table.concat(l) end
rcon.print("x from "..x0.." step "..c.."\n"..table.concat(o,"\n"))
