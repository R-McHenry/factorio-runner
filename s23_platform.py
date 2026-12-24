"""Stage 23: space science. Pods turned to platform parts; guns round the home works; the raid lessons."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s22_steam import *
NORTH = [(96,-31),(104,-31),(112,-31),(120,-31),(128,-31),(136,-29),(144,-27),(66,-26),(74,-26),(58,-24),(50,-26)]
HOME = [(20,5),(45,6),(72,4),(45,17),(76,-6),(26,-8)]
EAST = [(304,-62),(304,-58),(304,-40),(304,-36),(304,-20),(304,-16),(284,-70),(290,-72)]
FAR = [(418,-190),(418,-186),(420,-205),(420,-209),(384,-205),(384,-190)]
def pods():
    parts_pod(30,12,{"W":("solar-panel",10),"N":("piercing-rounds-magazine",400),"E":("electronic-circuit",400)},{"iron-plate":80,"copper-cable":60,"electronic-circuit":45,"steel-plate":40,"firearm-magazine":40,"copper-plate":60,"iron-gear-wheel":10})
    parts_pod(30,21,{"N":("pipe-to-ground",60),"E":("construction-robot",60),"S":("pipe",300),"W":("explosive-rocket",400)},{"iron-plate":120,"flying-robot-frame":10,"electronic-circuit":20,"explosives":90,"rocket":60,"pipe":60,"boiler":0,"steam-engine":0,"stone-furnace":0})
    parts_pod(39,12,{"S":("crusher",2),"W":("asteroid-collector",2),"N":("cargo-landing-pad",1),"E":("explosive-rocket",400)},{"steel-plate":50,"concrete":200,"processing-unit":20,"electric-engine-unit":20,"low-density-structure":40,"explosives":60,"rocket":50})
    parts_pod(57,12,{"N":("space-platform-foundation",100),"S":("copper-cable",400),"W":("firearm-magazine",300),"E":("electronic-circuit",300)},{"steel-plate":80,"copper-cable":120,"copper-plate":100,"iron-plate":80})
    parts_pod(66,12,{"N":("rocket",300),"E":("explosive-rocket",400),"S":("chemical-plant",4)},{"explosives":90,"rocket":60,"iron-gear-wheel":10,"iron-plate":60,"steel-plate":40,"electronic-circuit":20,"pipe":20,"piercing-rounds-magazine":10})
def ac_tap(n=600):
    p = Plan("advanced circuit tap"); p.ins(202, -33, W, "fast-inserter", **{**fl("advanced-circuit"), **K("advanced-circuit", n)}); p.chest(201, -33, "passive-provider-chest"); poles(p, [(202, -34)]); return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
