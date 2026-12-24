"""Stage 25: production and utility science from one pod beside the landing pad; robots carry the packs into the labs."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s24_west_goods import *
def science_pod():
    p = fast_pod(197, -19, {"N": ("utility-science-pack", 200), "E": ("production-science-pack", 200), "S": ("electric-furnace", 20), "W": ("productivity-module", 20)}, {"rail": 120})
    p.name = "science pod"; p.ents = [e for e in p.ents if (e["position"]["x"], e["position"]["y"]) not in ((203.5, -18.5), (202.5, -18.5))]     # a belt runs there: the east machine gives north
    p.ins(200, -21, N, "fast-inserter", **K("production-science-pack", 200)); p.chest(200, -22, "passive-provider-chest"); poles(p, [(200, -16)]); return p
def steel_pod():
    """rails, furnaces and production packs beside the steel store of the blue works station, which robots may now draw on"""
    p = fast_pod(258, 16, {"N": ("electric-furnace", 30), "E": ("rail", 400), "S": ("iron-stick", 300), "W": ("production-science-pack", 300)}, {"rail": 90, "steel-plate": 100, "stone": 60, "iron-stick": 60, "electric-furnace": 4, "productivity-module": 4})
    p.ents = [e for e in p.ents if (e["position"]["x"], e["position"]["y"]) not in ((263.5, 16.5), (264.5, 16.5))]     # the depot's rails are there
    p.ins(261, 18, S, "fast-inserter", **K("rail", 800)); p.chest(261, 19, "passive-provider-chest")
    p.name = "steel pod"; p.add("roboport", 246, 14); poles(p, [(244, 18), (250, 18)]); return p
def open_store(n=6):
    """the fullest steel chests turn into provider chests with what is in them"""
    return lua(f"local L=S.find_entities_filtered{{type='container',position={{241.5,22}},radius=7}} table.sort(L,function(a,b) return a.get_item_count('steel-plate')>b.get_item_count('steel-plate') end) local k=0 for i=1,math.min({n},#L) do if L[i].get_item_count('steel-plate')>0 and L[i].order_upgrade{{target='passive-provider-chest',force=F}} then k=k+1 end end P(k)")
PACKS = ("space-science-pack", "production-science-pack", "utility-science-pack", "military-science-pack")
def packs(each=8, box=(170, -50, 200, -20), kinds=PACKS):
    """robots top up the packs that no belt brings; one item request per lab can hold several kinds"""
    return lua(f"""local slot={{}} for i,x in pairs(prototypes.entity.lab.lab_inputs) do slot[x]=i-1 end local need={{}} local t=F.current_research if not t then P('no research') return end for _,i in pairs(t.research_unit_ingredients) do need[i.name]=true end local n=0
      for _,e in pairs(S.find_entities_filtered{{name='lab',force=F,area={{{{{box[0]},{box[1]}}},{{{box[2]},{box[3]}}}}}}}) do local inv=e.get_inventory(defines.inventory.lab_input) local m={{}}
        for _,k in pairs{{{','.join(f"'{k}'" for k in kinds)}}} do local c=inv.get_item_count(k) if need[k] and c<{each}/2 then m[#m+1]={{id={{name=k}},items={{in_inventory={{{{inventory=defines.inventory.lab_input,stack=slot[k],count={each}-c}}}}}}}} end end
        if #m>0 then for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=1}}) do q.destroy() end S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules=m}} n=n+1 end end P('labs asking',n)""")
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
