"""Stage 19: rocket fuel in every engine (a coal hand puts in five pieces at a time, so trains queued for coal), and crude by rail to the home refineries, whose wells have run low."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s18_taps import *
def rules2(coal=5, rf=2, fuel="Coal mine", but=()):
    """fuel first (rf=0: coal alone counts. With both, a train whose one engine holds coal and the other rocket fuel never leaves the stop), then: destination full -> Depot"""
    C = lambda n, k: f"{{type='fuel_item_count_any',compare_type='and',condition={{first_signal={{type='item',name='{n}'}},constant={k},comparator='<'}}}}"
    return lua(f"""local k=0 for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if s.group then for i=s.interrupt_count,1,-1 do s.remove_interrupt(i) end
      if not ({{{','.join(f"['{b}']=1" for b in but)}}})[s.group] then s.add_interrupt{{name='fuel',inside_interrupt=false,conditions={{{C('coal', coal) + (',' + C('rocket-fuel', rf) if rf else '')}}},targets={{{{station='{fuel}',wait_conditions={{{{type='time',compare_type='or',ticks=1200}}}}}}}}}} end
      s.add_interrupt{{name='wait',inside_interrupt=false,conditions={{{{type='destination_full_or_no_path',compare_type='or'}}}},targets={{{{station='Depot',wait_conditions={{{{type='time',compare_type='or',ticks=300}}}}}}}}}} k=k+1 end end P('rules on',k)""")
def fuel_up(item="rocket-fuel", n=10, low=5, everywhere=False):
    """robots bring fuel to every engine that stands still in their reach and holds fewer than `low` pieces of it (any fuel counts when coal is brought); returns those out of reach"""
    L = jl(f"""R={{}} for _,e in pairs(S.find_entities_filtered{{name='locomotive',force=F}}) do local i=e.get_fuel_inventory() local c=i.get_item_count('{item}') local all=i.get_item_count()
      if c<{low} and ('{item}'~='coal' or all<{low}) then
        if e.train.speed==0 then for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=3}}) do if q.proxy_target==e then q.destroy() end end
          local slot for j=1,#i do if not slot and (not i[j].valid_for_read or i[j].name=='{item}') then slot=j-1 end end
          if slot then S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='{item}'}},items={{in_inventory={{{{inventory=defines.inventory.fuel,stack=slot,count={n}-c}}}}}}}}}}}} end end
        R[#R+1]={{math.floor(e.position.x),math.floor(e.position.y),all,S.find_logistic_network_by_position(e.position,F)~=nil}} end end""") or []
    print("  engines short of", item, len(L)); return [l for l in L if not l[3]]
def norules():
    """only the depot rule; fuel is brought by robots"""
    return lua(f"""local k=0 for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if s.group then for i=s.interrupt_count,1,-1 do s.remove_interrupt(i) end
      s.add_interrupt{{name='wait',inside_interrupt=false,conditions={{{{type='destination_full_or_no_path',compare_type='or'}}}},targets={{{{station='Depot',wait_conditions={{{{type='time',compare_type='or',ticks=300}}}}}}}}}} k=k+1 end end P('rules on',k)""")
def unjam(station="Coal mine"):
    """sends trains off that sit at, or wait for, a stop an interrupt gave them: the extra record goes, the round goes on"""
    return lua(f"local k=0 for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() local rs=s.get_records() local r=rs[s.current] if r and r.temporary and r.station=='{station}' then local i=s.current s.remove_record({{schedule_index=i}}) local n=#s.get_records() s.go_to_station(math.min(i,n)) k=k+1 end end P('sent on',k)")
def crude_north():
    """pumps at the Oil works platform in place of four iron slots, and a pipe up to the crude line of the home refineries"""
    p = Plan("crude north")
    for y in (20, 27): p.add("pump", 112, y, E)
    for y in range(20, 28): p.add("pipe", 114, y)
    for x in (115, 116, 117, 118): p.add("pipe", x, 20)
    for a, b in ((19, 9), (8, 2), (1, -9), (-10, -20)): p.add("pipe-to-ground", 118, a, 8); p.add("pipe-to-ground", 118, b, 0)
    for y in (-21, -22, -23, -24): p.add("pipe", 118, y)
    for x in (119, 120, 121): p.add("pipe", x, -24)
    return p
def crude_train2():
    p = Plan("crude train 2"); train(p, YARD, None, "Crude oil", "Oil works", wagon="fluid-wagon", group="Crude north", cond=[{"type": "full", "compare_type": "or"}, {"type": "time", "compare_type": "or", "ticks": 18000}]); return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
