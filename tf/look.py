"""How the base does, in a few lines: furnaces, trains that stand, works that lack, flows of the last ten minutes."""
from s37_oil_boost import *
def furnaces(): return jl("R={} for _,b in pairs{{'fe1',90,95,160,160},{'cu',160,95,225,160},{'st',226,95,290,160},{'fe2',320,95,400,160}} do local c={} for _,d in pairs(S.find_entities_filtered{type='furnace',area={{b[2],b[3]},{b[4],b[5]}}}) do local k=d.status c['s'..k]=(c['s'..k] or 0)+1 end R[b[1]]=c end")
def trains(): return jl("R={} for _,t in pairs(game.train_manager.get_trains{surface=S}) do R[#R+1]={t.group,t.state,t.schedule.records[t.schedule.current].station,math.floor(t.front_stock.position.x),math.floor(t.front_stock.position.y),t.get_item_count(),t.carriages[1].get_fuel_inventory().get_item_count('coal'),t.carriages[1].get_fuel_inventory().get_item_count('rocket-fuel')} end")
def lack(): return jl("R={} for _,d in pairs(S.find_entities_filtered{type={'assembling-machine'}}) do if d.status~=1 and d.status~=32 then local r=d.get_recipe() local k=(r and r.name or '-')..' '..math.floor(d.position.x/50)*50 ..' s'..d.status R[k]=(R[k] or 0)+1 end end")
def flows(how="ten_minutes"): return jl("R={} for _,st in pairs{'iron-plate','copper-plate','steel-plate','electronic-circuit','advanced-circuit','processing-unit','low-density-structure','plastic-bar','iron-ore','copper-ore','coal','stone','chemical-science-pack','production-science-pack','utility-science-pack'} do local s=F.get_item_production_statistics(S) R[st]={math.floor(s.get_flow_count{name=st,category='input',precision_index=defines.flow_precision_index."+how+"}),math.floor(s.get_flow_count{name=st,category='output',precision_index=defines.flow_precision_index."+how+"})} end")
def goods(): return jl("R={} for _,st in pairs(game.train_manager.get_train_stops{surface=S}) do if not st.backer_name:find('Depot') then local c={} for _,d in pairs(S.find_entities_filtered{type={'container','logistic-container'},area={{st.position.x-6,st.position.y-24},{st.position.x+10,st.position.y+24}}}) do for _,v in pairs(d.get_inventory(1).get_contents()) do c[v.name]=(c[v.name] or 0)+v.count end end R[st.backer_name..' '..math.floor(st.position.x)]=c end end")
def look():
    print(furnaces(), watts(), f"{tick()/3600:.0f}"); [print("  ", *t) for t in trains()]; print(lack()); print(flows())
def missing(*recipes):
    """what each stopped machine on these recipes lacks: recipe, place, status, {item: n}"""
    q = "{" + ",".join(f"['{r}']=true" for r in recipes) + "}"
    return jl(f"R={{}} local Q={q} for _,d in pairs(S.find_entities_filtered{{type='assembling-machine'}}) do local r=d.get_recipe() if r and Q[r.name] then local c={{}} local f=d.get_fluid_contents() for _,i in pairs(r.ingredients) do local n=i.type=='fluid' and math.floor(f[i.name] or 0) or d.get_inventory(defines.inventory.crafter_input).get_item_count(i.name) if n<i.amount then c[i.name]=n end end R[#R+1]={{r.name:sub(1,14),d.position.x,d.position.y,d.status,c}} end end")
def chart(x0, y0, x1, y1):
    """a small letter map: belts by direction, hands i, poles o, chests c, pipes p, the rest by first letter"""
    E_ = jl(f"R={{}} for _,e in pairs(S.find_entities_filtered{{area={{{{{x0},{y0}}},{{{x1},{y1}}}}}}}) do if e.force==F or e.type=='cliff' then local b=e.bounding_box R[#R+1]={{e.type,math.floor(b.left_top.x+.3),math.floor(b.left_top.y+.3),math.ceil(b.right_bottom.x-.3),math.ceil(b.right_bottom.y-.3),e.direction,e.name}} end end")
    G = [["."]*(x1-x0) for _ in range(y1-y0)]
    A = {0: "^", 4: ">", 8: "v", 12: "<"}
    for t, a, b, c, d, r, n in E_:
        ch = {"transport-belt": A.get(r, "?"), "inserter": "i", "electric-pole": "o", "container": "c", "logistic-container": "c", "pipe": "p", "pipe-to-ground": "u", "underground-belt": "n", "splitter": "s", "straight-rail": "=", "curved-rail-a": "=", "curved-rail-b": "="}.get(t, n[0].upper())
        for y in range(max(b, y0), min(d, y1)):
            for x in range(max(a, x0), min(c, x1)): G[y-y0][x-x0] = ch
    print("x", x0); [print(f"{y0+i:5d} "+"".join(r)) for i, r in enumerate(G)]
def plant():
    """boilers (status, coal), engines by status, drills of the mine, coal on the plant's belt"""
    return jl("""local function by(q) local c={} for _,e in pairs(S.find_entities_filtered(q)) do local k='s'..e.status c[k]=(c[k] or 0)+1 end return c end
      local b={} for _,e in pairs(S.find_entities_filtered{name='boiler',area={{370,-230},{425,-150}}}) do if e.status~=1 then b[#b+1]={e.position.x,e.position.y,e.status,e.get_fuel_inventory().get_item_count()} end end
      local s=0 for _,e in pairs(S.find_entities_filtered{name='steam-engine'}) do local f=0 for _,v in pairs(e.get_fluid_contents()) do f=f+v end s=s+f end
      local t={} for _,y in pairs{-154,-160,-170,-180,-190,-200,-210,-217} do local l=S.find_entities_filtered{type={'transport-belt','underground-belt'},position={402.5,y+.5},radius=.6}[1] t[#t+1]=l and (#l.get_transport_line(1)..'/'..#l.get_transport_line(2)) or '-' end
      R={boilers=by{name='boiler'},idle=b,engines=by{name='steam-engine'},steam=math.floor(s/#S.find_entities_filtered{name='steam-engine'}),drills=by{type='mining-drill',area={{370,-190},{430,-130}}},belt=t}""")
