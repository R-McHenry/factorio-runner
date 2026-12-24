"""feed.py: robots die on the walls, and nothing put new ones into the ports: at 35 h not one builder lived, with fifty in a chest. Two ports count their network's builders (signal-T) and a hand beside each lets a spare in while they are under the mark."""
from sulfur3 import *
T4 = {"type": "virtual", "name": "signal-T"}
def feed(w):
    with w.stage("feed"):
        for px, py, hx, n in ((52, -2, 54, 60), (100, -2, 102, 60)):
            p = w.at[px, py]; p.attrs.update(read_items_mode=0, read_robot_stats=True, total_construction_output_signal=T4)
            c = w.put("requester-chest", hx + 1, py, request_filters=request(construction_robot=20)); h = w.put("inserter", hx, py, "E", on=("signal-T", "<", n)); w.link(p, h, "red")
        w.pole(102, 0, "main"); w.pole(54, 0, "main")
    return w
def all_feed(): return feed(all_sulfur3())
if __name__ == "__main__":
    w = all_feed(); w.write(only=["feed"]); print(w.bill("feed"))
    L = open("out/feed.fkp").read()
