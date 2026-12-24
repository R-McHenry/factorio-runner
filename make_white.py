"""White packs on the raft again: her magazine press becomes a pack maker while she stands full of rounds over Nauvis (white_on), and a press again (white_off).
Writes out/white_on.fkp, out/white_off.fkp."""
from isle import *
from make_raft import when, js_
def two(items): return "use_filters=true filters=" + js([{"index": k + 1, "name": i, "quality": "normal", "comparator": "="} for k, i in enumerate(items)])
for name, recipe, items, cond in (("white_on", "space-science-pack", ("iron-plate", "carbon", "ice"), when("space-science-pack", "<", 700)), ("white_off", "firearm-magazine", ("iron-plate",), when("firearm-magazine", "<", 1800)), ("press_3000", "firearm-magazine", ("iron-plate",), when("firearm-magazine", "<", 3000))):
    d = Draw("wh_"); d.put("m", "assembling-machine-2", 6, 3, None, f"recipe={recipe}"); d.put("m", "inserter", 4, 3, "W", two(items) + " " + cond); save(d.layout(), name)
