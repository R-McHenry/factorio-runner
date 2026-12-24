-- puts in front of the queue the research whose scarcest pack is most plentiful in store (progress is kept when a research is laid aside)
local f=game.forces.player local s=game.surfaces.vulcanus
local stock={} for _,n in pairs(f.logistic_networks.vulcanus or {}) do for _,p in ipairs{"automation","logistic","military","chemical","production","utility","space","metallurgic"} do local k=p.."-science-pack" stock[k]=(stock[k] or 0)+n.get_item_count(k) end end
local skip={} for _,w in ipairs(ARGS.words) do skip[w]=true end
local cur=f.current_research local best,bs
for name,t in pairs(f.technologies) do
  if t.enabled and not t.researched and not skip[name] and #t.research_unit_ingredients>=3 then
    local ok=true for _,p in pairs(t.prerequisites) do if not p.researched then ok=false end end
    if ok then local m=1e9 local kinds=0 for _,i in pairs(t.research_unit_ingredients) do kinds=kinds+1 m=math.min(m,(stock[i.name] or 0)/i.amount) end
      m=math.min(m,150) if m>30 then m=m+kinds*60 end                   -- the dear ones first, while their packs last
      if cur and cur.name==name and m>30 then m=m+80 end
      if not bs or m>bs then best,bs=name,m end end end end
if best and (not cur or cur.name~=best) then local q={best} for _,x in ipairs(f.research_queue) do if x.name~=best and #q<7 then q[#q+1]=x.name end end f.research_queue=q rcon.print(string.format("%.1f h ",game.tick/216000)..best.." "..math.floor(bs)) end
