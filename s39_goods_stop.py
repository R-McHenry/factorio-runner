"""Stage 39: `Oil works` was the unloading stop of five trains (two crude, coal, steel, west goods): full crude trains stood in the depots while the refineries
ran dry. The depot at (267,9) becomes `Home goods`: steel and the west's goods go into provider chests that the robots draw on; crude and coal keep `Oil works`."""
from s38_home_steam import *
from line import Plat, W1, W2
ST2 = dict(c=265, end=8, side="n")
def home_goods():
    p = Plan("home goods"); q = Plat(ST2, False)
    for slots, pole in ((W1, 11), (W2, 18)):
        for t in slots: p.ins(*q.at(1, t), q.out, "fast-inserter"); p.chest(*q.at(2, t), "passive-provider-chest")
        poles(p, [q.at(2, pole)])
    return p
def goods_name(): return lua("for _,e in pairs(S.find_entities_filtered{name='train-stop',position={267,9},radius=1.5}) do e.backer_name='Home goods' P(e.backer_name,e.trains_limit) end")
def goods_calls():
    return (calls("Plates to red-green", [("West goods", {"low-density-structure": 200}, 240), ("Home goods", "empty", 40)]),
            calls("Steel", [("Steel", {"steel-plate": 3000}, 120), ("Blue works goods", "empty", 40), ("Home goods", "empty", 40)]),
            calls("Coal 2", [("Coal mine", "full", 120), ("Steel works", "empty", 40), ("Oil works", "empty", 40)]),
            calls("Crude", [("Crude oil", "full", 120), ("Oil works", "empty", 60)]), calls("Crude north", [("Crude oil", "full", 120), ("Oil works", "empty", 60)]))
def crude_tanks():
    """three tanks (75,000) beside the pumps: before, a crude train emptied only as fast as the refineries drank and left after its minute still half full"""
    p = Plan("crude tanks"); p.add("pipe", 119, 20); [p.raw("storage-tank", x, y, 0) for x, y in ((120.5, 22.5), (122.5, 25.5), (124.5, 28.5))]; return p
