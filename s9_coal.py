"""Stage 9: more coal, and two coal trains, one for the plate smelters and one for steel and oil"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s8_west import *
def coal_south():
    p = Plan("coal south")
    for x in (48, 51, 54): p.add(DR, x, 58, S)
    for x in (48, 51): p.add(DR, x, 62, N)
    p.belt([(48, 61), (57, 61)]); poles(p, [(54, 62), (57, 62), (57, 60)]); return p
def coal_split(sec=150):
    """two coal trains: group Coal goes to the plate smelters, group Coal 2 to steel and oil"""
    R = lambda names: "".join(f"s.add_record{{station='{n}',wait_conditions={{{{type='time',compare_type='or',ticks={sec*60}}},{{type='inactivity',compare_type='or',ticks=300}}}}}} " for n in names)
    M = "s.add_record{station='Coal mine',wait_conditions={{type='full',compare_type='or'},{type='inactivity',compare_type='or',ticks=900},{type='time',compare_type='or',ticks=7200}}} "
    return lua(f"""for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() local g=s.group if g=='Coal' or g=='Coal 2' then for i=#s.get_records(),1,-1 do s.remove_record({{schedule_index=i}}) end {M}
      if g=='Coal' then {R(["Fe smelter", "Cu smelter"])} else {R(["Steel works", "Oil works"])} end s.go_to_station(1) P(g,#s.get_records()) end end""")
def coal2():
    p = Plan("coal train 2"); train(p, dict(c=-17, side="s", end=98), "coal", "Coal mine", "Steel works", group="Coal 2"); return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
