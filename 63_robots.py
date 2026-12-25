"""Step 63 (168h): robots for Vulcanus. Nothing takes a robot out of a roboport but taking the port up, so for a minute all orders rest (the target combinators' own switch), the robots come home, the spider's robots take the port up with all in it and set it again; ten logistic robots stay with the spider, the rest go back."""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
from brain import *; s51 = importlib.import_module("51_arms")
AT = "{{-18.5,.5},{-16.5,5.5},{-16.5,10.5},{-16.5,15.5},{-16.5,20.5},{-16.5,25.5},{-16.5,30.5}}"
def switch(g, on): g.lua(f"for _,p in pairs{AT} do S.find_entity('constant-combinator',p).get_or_create_control_behavior().enabled={'true' if on else 'false'} end")
TR = "S.find_entities_filtered{name='spidertron'}[1].get_inventory(defines.inventory.spider_trunk)"; RP = "S.find_entity('roboport',{8,8})"
if __name__ == "__main__":
    # What it did: the port's own robots took it up, not the spider's, and carried the 50 logistic robots off one by one; then no port was left to land in. The spider needs a spare roboport and a storage chest in its trunk beforehand (they were fetched by taking up the chest that held them).
    g = Game(sys.argv[1]); g.studies = False; learn(g); fetch(g, {"roboport": 1}); switch(g, False)
    spid(g, "go", "14,14"); print("home", g.until(f"{RP}.get_inventory(1).get_item_count('logistic-robot')>=30", 300, 5, "robots home"), g.clock(), flush=True)
    b = s51.s19.s9.whole().part(lambda x, y, n: n == "roboport" or (n == "medium-electric-pole" and abs(x-8.5) < .1 and abs(y-11.5) < .1))
    g.lua(RP+".order_deconstruction(F)"); print("up", g.until(RP+"==nil", 120, 2, "port up")); print(g.paste(b), g.until(RP+"~=nil", 120, 2, "port set"), flush=True); g.run(60)
    g.lua(f"local e={RP} S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='logistic-robot'}},items={{in_inventory={{{{inventory=defines.inventory.roboport_robot,stack=1,count=40}}}}}}}}}}}}"); g.run(60); switch(g, True); g.run(30); print(g.tell()[:500])
