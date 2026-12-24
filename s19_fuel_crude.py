"""Stage 19: rocket fuel in every engine (a coal hand puts in five pieces at a time, so trains queued for coal), and crude by rail to the home refineries, whose wells have run low."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s18_taps import *
def rules2(coal=5, rf=2, fuel="Coal mine"):
    """fuel first (only when an engine has neither coal nor rocket fuel), then: destination full -> Depot"""
    C = lambda n, k: f"{{type='fuel_item_count_any',compare_type='and',condition={{first_signal={{type='item',name='{n}'}},constant={k},comparator='<'}}}}"
    return lua(f"""local k=0 for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if s.group then for i=s.interrupt_count,1,-1 do s.remove_interrupt(i) end
      s.add_interrupt{{name='fuel',inside_interrupt=false,conditions={{{C('coal', coal)},{C('rocket-fuel', rf)}}},targets={{{{station='{fuel}',wait_conditions={{{{type='time',compare_type='or',ticks=1200}}}}}}}}}}
      s.add_interrupt{{name='wait',inside_interrupt=false,conditions={{{{type='destination_full_or_no_path',compare_type='or'}}}},targets={{{{station='Depot',wait_conditions={{{{type='time',compare_type='or',ticks=300}}}}}}}}}} k=k+1 end end P('rules on',k)""")
def fuel_up(n=20, low=8):
    """robots bring rocket fuel to every engine that stands still and holds fewer than `low`; call it now and then"""
    return lua(f"""local k,z=0,0 for _,e in pairs(S.find_entities_filtered{{name='locomotive',force=F}}) do local i=e.get_fuel_inventory() local c=i.get_item_count('rocket-fuel') if c<{low} then z=z+1 end
      for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=3}}) do if q.proxy_target==e then q.destroy() end end
      if c<{low} and e.train.speed==0 and S.find_logistic_network_by_position(e.position,F) then local slot for j=1,#i do if not slot and (not i[j].valid_for_read or i[j].name=='rocket-fuel') then slot=j-1 end end
        if slot then S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='rocket-fuel'}},items={{in_inventory={{{{inventory=defines.inventory.fuel,stack=slot,count=math.min({n},10)-c}}}}}}}}}}}} k=k+1 end end end P('engines low',z,'asking',k)""")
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
