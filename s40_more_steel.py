"""Stage 40: steel holds back purple science (a pack eats 8 steel in rails and furnaces). The steel works used one side of its platform only; now the other side has
24 furnaces too, and its iron train waits for a real load."""
from s39_goods_stop import *
from line import smelter
ST_IN = dict(c=233, side="s", end=98)
def steel_two(furnace="steel-furnace"):
    p = Plan("steel two"); unload(p, ST_IN, False, item="iron-plate", coal=True, hand="inserter", chest="iron-chest")
    smelter(p, ST_IN, ("e",), furnace=furnace); p.belt([(243, 100), (243, 124)])
    return p
def iron_for_steel(): return calls("Iron to steel", [("Iron", {"iron-plate": 6000}, 90), ("Steel works", "empty", 45)])
def steel_out(): return calls("Steel", [("Steel", {"steel-plate": 1500}, 90), ("Home goods", "empty", 40), ("Blue works goods", "empty", 30)])
