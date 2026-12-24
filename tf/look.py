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
