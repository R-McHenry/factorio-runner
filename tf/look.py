"""a short look at the running game: python tf/look.py"""
from bp import *
def power():
    return lua("""local d=S.find_entities_filtered{type='electric-pole',force=F,limit=1}[1] local st=d.electric_network_statistics local a={} local mk,us=0,0
     for n,_ in pairs(st.output_counts) do local v=st.get_flow_count{name=n,category='output',precision_index=defines.flow_precision_index.one_minute}*60/1e6 mk=mk+v a[#a+1]=n..' '..string.format('%.2f',v) end
     for n,_ in pairs(st.input_counts) do us=us+st.get_flow_count{name=n,category='input',precision_index=defines.flow_precision_index.one_minute}*60/1e6 end
     local R=S.find_entities_filtered{name='nuclear-reactor'} for _,r in pairs(R) do a[#a+1]='reactor '..math.floor(r.temperature)..'C' end
     P(string.format('MW made %.2f used %.2f ',mk,us)..table.concat(a,', '))""")
def robots():
    return lua("for _,n in pairs(F.logistic_networks.nauvis or {}) do P('net',#n.cells,'ports; builders',n.available_construction_robots..'/'..n.all_construction_robots,'carriers',n.available_logistic_robots..'/'..n.all_logistic_robots) end")
def flow(*items, prec="one_minute"):
    L = ",".join(f"'{i}'" for i in items)
    return jl(f"R={{}} local s=F.get_item_production_statistics(S) for _,n in pairs{{{L}}} do R[n]=string.format('%.0f/%.0f',s.get_flow_count{{name=n,category='input',precision_index=defines.flow_precision_index.{prec}}},s.get_flow_count{{name=n,category='output',precision_index=defines.flow_precision_index.{prec}}}) end")
def bad(types=("assembling-machine", "furnace", "mining-drill", "lab")):
    for k, v in sorted(status(types=types).items()): print("   ", v, k)
if __name__ == "__main__":
    print(f"[{tick()/3600:.1f} min] research", queue()); print(power()); print(robots())
    print("a minute made/used:", flow("iron-ore","copper-ore","coal","stone","iron-plate","copper-plate","steel-plate","iron-gear-wheel","electronic-circuit","automation-science-pack","logistic-science-pack","chemical-science-pack"))
    bad(); print("ghosts", ghosts()); print("stock", stock())
    print("enemies killed/lost:", lua("local k=F.get_kill_count_statistics(S) local n=0 for a,b in pairs(k.input_counts) do n=n+b end local m=0 for a,b in pairs(k.output_counts) do m=m+b end P(n,m,'evolution',game.forces.enemy.get_evolution_factor(S))"))
def load(n=12, prec="one_minute"):
    """MW made and used on the main grid, by machine"""
    return jl(f"""local p=S.find_entities_filtered{{name='roboport'}}[1] local q=S.find_entities_filtered{{type='electric-pole',position=p.position,radius=30}}[1] local st=q.electric_network_statistics local r={{}} for _,c in pairs{{'input','output'}} do local t={{}} for k in pairs(c=='input' and st.input_counts or st.output_counts) do local n=type(k)=='string' and k or k t[#t+1]={{n,math.floor(st.get_flow_count{{name=n,category=c,precision_index=defines.flow_precision_index.{prec},count=false}}*60/1e4)/100}} end table.sort(t,function(a,b) return a[2]>b[2] end) local o={{}} for i=1,math.min({n},#t) do o[i]=t[i][1]..' '..t[i][2] end r[c]=o end R=r""")
def stores(*names):
    """what the chests of these stations hold"""
    q = "{" + ",".join(f"['{n}']=1" for n in names) + "}"
    for r in jl(f"R={{}} local Q={q} for _,s in pairs(S.find_entities_filtered{{name='train-stop'}}) do if Q[s.backer_name] then local t={{}} for _,c in pairs(S.find_entities_filtered{{type={{'container','logistic-container'}},area={{{{s.position.x-9,s.position.y-32}},{{s.position.x+13,s.position.y+32}}}}}}) do for _,i in pairs(c.get_inventory(1).get_contents()) do t[i.name]=(t[i.name] or 0)+i.count end end R[#R+1]={{s.backer_name,t}} end end"): print("  ", *r)
def round_(word=""):
    """trains whose group holds the word: state, goal, place, load"""
    for r in jl(f"R={{}} for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if s.group:find('{word}') then local c={{}} for _,i in pairs(t.get_contents()) do c[#c+1]=i.name..' '..i.count end R[#R+1]={{s.group,t.state,s.get_records()[s.current].station,math.floor(t.front_stock.position.x),table.concat(c,', ')}} end end"): print("  ", *r)
