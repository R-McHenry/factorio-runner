"""Stage 12: gun posts at the places that were hit or lie outermost. After the first raid (game minute ~570) cost the far copper mine."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s11_west_oil import *
from war import *
POSTS = {"iron smelter": [(94, 104), (94, 107), (94, 110)], "steel": [(217, 104), (217, 107)], "copper smelter": [(155, 104), (155, 107)],
         "red-green": [(166, -16), (166, -19), (166, -22)], "blue": [(210, -52), (213, -52), (216, -52)], "home north": [(2, -22), (5, -22), (8, -22)],
         "copper mine": [(-62, 22), (-62, 25), (-62, 28)], "iron near": [(-22, 78), (-22, 81)], "iron mine": [(278, -58), (278, -55)]}
def posts(names, mags=10):
    for n in names: post(POSTS[n], mags, n)
def raise_dead():
    """how many pieces stand as ghosts because they died, by place"""
    return jl("R={} for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do local k=math.floor(e.position.x/50)*50 ..','..math.floor(e.position.y/50)*50 R[k]=(R[k] or 0)+1 end")
def send(group, i):
    """a train goes to call number i of its round now"""
    return lua(f"for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if s.group=='{group}' then s.go_to_station({i}) P('sent',t.id) break end end")
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
