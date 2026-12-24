"""Stage 7: depots. A train whose next stop is taken leaves its platform and waits in a depot stub, so no two trains wait on each other."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s6_blue import *
DEPOTS = [(15, "s"), (41, "s"), (-17, "s"), (291, "s"), (265, "n")]
def depots(which=DEPOTS):
    p = Plan("depots")
    for c, s in which: stub(p, c, s, "Depot")
    return p
def rules(fuel="Coal mine", n=5):
    """fuel first, then: destination full -> Depot"""
    return lua(f"""local k=0 for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if s.group then for i=s.interrupt_count,1,-1 do s.remove_interrupt(i) end
      s.add_interrupt{{name='fuel',inside_interrupt=false,conditions={{{{type='fuel_item_count_any',compare_type='or',condition={{first_signal={{type='item',name='coal'}},constant={n},comparator='<'}}}}}},targets={{{{station='{fuel}',wait_conditions={{{{type='time',compare_type='or',ticks=1800}}}}}}}}}}
      s.add_interrupt{{name='wait',inside_interrupt=false,conditions={{{{type='destination_full_or_no_path',compare_type='or'}}}},targets={{{{station='Depot',wait_conditions={{{{type='time',compare_type='or',ticks=300}}}}}}}}}} k=k+1 end end P('rules on',k)""")
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
