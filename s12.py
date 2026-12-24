"""Stage 12: Gleba. The spidertron rides Swift there with a camp; robots build it, learn the trees by taking them down, take a nest for eggs,
make the towers and the chambers on the spot; then the works of gleba.py. Written so the bench can play the same lines (gland.plan)."""
from gen import *
import re
KEEP=re.search(r'KEEP="([^"]+)"',open(H+"/s10.py").read()).group(1)+" recycling electromagnetic-science-pack planet-discovery-gleba repair-pack quality-module-2 epic-quality"
CAMP="construction-robot=50 cargo-landing-pad=1 roboport=4 storage-chest=4 burner-inserter=4 offshore-pump=2 landfill=100 medium-electric-pole=32 solid-fuel=50"
CAMPB="boiler=2 steam-engine=4 pipe=30 requester-chest=5 fast-inserter=1 big-electric-pole=5 logistic-robot=40 solid-fuel=150"      # a pod holds ten stacks: two pods
CAMPC="gun-turret=16 firearm-magazine=400 landfill=300 repair-pack=50"
CAMPD="iron-plate=300 electronic-circuit=100 steel-plate=100 assembling-machine-2=2 fast-inserter=26 requester-chest=13 passive-provider-chest=10"
LATER="gun-turret=30 firearm-magazine=800 medium-electric-pole=30 landfill=200 solid-fuel=100 repair-pack=50 construction-robot=20 logistic-robot=100 big-electric-pole=8"
def add(*a):
    d={}
    for w in " ".join(a).split(): k,v=w.split("="); d[k]=d.get(k,0)+int(v)
    return " ".join(f"{k}={v}" for k,v in d.items())
def strike(x,y,X,Y): return f"decon {x},{y},{X},{Y} on gleba"
def land(k):
    """the lines after the spidertron stands at (-36,-310); k: how many minutes the bench may cut nothing"""
    def learn(tech,e,x,y,r): return f"game --file lua/mined.lua on=gleba tech={tech} entity={e} x={x} y={y} r={r}"
    return "\n  ".join(f'''game --file lua/spider.lua drop platform=swift over=gleba x=-31 y=-306 spiders=0 {CAMPB}
game --file lua/spider.lua drop platform=swift over=gleba x=-40 y=-306 spiders=0 {CAMPC}
game --file lua/spider.lua drop platform=swift over=gleba x=-36 y=-303 spiders=0 {CAMPD}
at +1m
game --file spider.lua empty x=-33 y=-312 radius=12 unit=scout
at +1m
game --file spider.lua empty x=-33 y=-312 radius=12 unit=scout
at +1m
k2: game --file spider.lua state unit=scout
when arrived g-1
game --file spider.lua go -44,-304 unit=g-1
at +1m
c: paste out/gleba_camp.fkp @0,0 ghosts force on gleba
game --file spider.lua go -52,-301 unit=g-1
at +6m
game --file spider.lua go -47,-292 unit=g-1
at +5m
game --file spider.lua go -50,-309 unit=g-1
at +5m
game --file spider.lua go -53,-298 unit=g-1
at +2m
carry solid-fuel 50 in @-54,-306 --name requester-chest on gleba
carry solid-fuel 50 in @-54,-309 --name requester-chest on gleba
carry logistic-robot 40 in @-55,-297 --name roboport on gleba
at +3m
game --file spider.lua requests construction-robot=30 unit=g-1
game --file spider.lua trash unrequested=yes unit=g-1
game --file lua/cargo.lua pad=gleba list=1 {LATER}
f: paste out/gleba_far.fkp @0,0 ghosts force on gleba
at +2m
g: paste out/gleba_guard.fkp @0,0 ghosts force on gleba
at +4m
request @-54,-306 requester-chest jellynut=20 solid-fuel=50 on gleba
request @-54,-309 requester-chest jellynut=20 solid-fuel=50 on gleba
game --file lua/clear.lua on=gleba box=-100,-340,-8,-270
game --file lua/clear.lua on=gleba box=-84,-392,-62,-373
game --file lua/clear.lua on=gleba box=-8,-296,-3,-290
game --file lua/clear.lua on=gleba box=-18,-252,0,-228
game --file lua/clear.lua on=gleba box=-115,-345,30,-215
at +10m
{learn("agriculture","iron-stromatolite",-6,-293,4)}
{learn("yumako","yumako-tree",-71,-375,4)}
{learn("jellynut","jellystem",-4,-230,3)}
t: paste out/gleba_towers.fkp @0,0 ghosts force on gleba
w: paste out/gleba_works.fkp @0,0 ghosts force on gleba
at +30s
request @-34,-310 requester-chest stone=1 on gleba
at +30s
request @-34,-305 requester-chest steel-plate=20 electronic-circuit=6 spoilage=40 landfill=2 on gleba
recipe @-37,-304 assembling-machine-2 agricultural-tower on gleba
when arrived g-towers
decon -35,-305,-35,-305 on gleba
recipe @-37,-304 assembling-machine-2 biochamber on gleba
at +10s
at +20s
request @-34,-305 requester-chest iron-plate=120 electronic-circuit=30 nutrients=30 pentapod-egg=1 landfill=6 on gleba
paste fast-inserter @-35,-305 E ghosts on gleba
at +5m
game --file spider.lua requests construction-robot=30 gun-turret=14 firearm-magazine=300 landfill=60 repair-pack=20 unit=g-towers
at +3m
request @-34,-310 requester-chest spoilage=100 on gleba
nb: game --file spider.lua state unit=g-towers
when arrived g-clear
game --file spider.lua go -18,-318 unit=g-clear
game --file lua/clear.lua on=gleba box=-115,-372,-86,-342
when arrived g-chambers
request @-34,-305 requester-chest iron-plate=20 on gleba
e: paste out/gleba_eggs.fkp @0,0 ghosts force on gleba
g2: paste out/gleba_guard2.fkp @0,0 ghosts force on gleba
at +7m
request @-54,-306 requester-chest jellynut=5 pentapod-egg=50 on gleba
request @-54,-309 requester-chest jellynut=5 pentapod-egg=50 on gleba
at +4m
request @-54,-306 requester-chest jellynut=20 solid-fuel=50 on gleba
request @-54,-309 requester-chest jellynut=20 solid-fuel=50 on gleba
at +2m
pk: paste out/gleba_packs.fkp @0,0 ghosts force on gleba
at +20m
request @-54,-306 requester-chest jellynut=5 jelly=50 yumako-mash=50 on gleba
request @-54,-309 requester-chest jellynut=5 jelly=50 yumako-mash=50 on gleba'''.split("\n"))
ON='''on hunt1 repeat 10s when done k2 do game --file lua/hunt.lua on=gleba unit=UNIT home=-44,-304 at=-45,-300 r=74 free=34 n=14 done=g-1
on hunt2 repeat 10s when done nb do game --file lua/hunt.lua on=gleba unit=g-towers home=-44,-304 at=-100,-358 r=25 free=34 n=14 done=g-clear
on f1 repeat 1m when done w do game --file lua/flag.lua on=gleba need=agricultural-tower:2 from=g-1 label=g-towers
on f2 repeat 20s when done nb do game --file lua/flag.lua on=gleba need=biochamber:6 from=g-clear label=g-chambers
on arm repeat 20s when done k2 do game --file lua/arm.lua on=gleba n=10 low=5'''
if __name__=="__main__":
    AB=",".join(w.replace("=",":") for w in CAMP.split())+",spidertron:1"
    GOODS=add(CAMP,CAMPB,CAMPC,CAMPD,LATER,"iron-plate=900")      # the ship turns iron into rounds on the way
    made="\n  ".join(mk(n,k,hand="fast-inserter",**x) for n,k,x in (("roboport",4,{}),("steam-engine",4,{}),("boiler",2,{}),("burner-inserter",4,{}),("offshore-pump",2,{}),("cargo-landing-pad",1,{}),("iron-stick",260,{}),
        ("medium-electric-pole",70,{"copper_cable":40}),("big-electric-pole",13,{}),("landfill",650,{}),("logistic-robot",140,{}),("construction-robot",70,{}),("requester-chest",18,{}),("passive-provider-chest",10,{}),("fast-inserter",30,{}),
        ("repair-pack",100,{}),("gun-turret",50,{}),("firearm-magazine",2000,{}),("assembling-machine-1",3,{}),("assembling-machine-2",3,{})))
    plan("s12",'''# Stage 12: the landing on Gleba.
from s11
on fort0 repeat 10m when have firearm-magazine >= 20 do game --file lua/fort2.lua n=80 low=15
on keep repeat 10m when alert no-research do research {{KEEP}}
on hand repeat 10m when free fast-inserter >= 1 do paste fast-inserter @18,29 N ghosts
on west repeat 2h when free firearm-magazine >= 300 do carry firearm-magazine 200 in @-105,139 --name steel-chest
on west2 repeat 4h when free gun-turret >= 6 do carry gun-turret 5 in @-105,139 --name steel-chest
on west3 repeat 4h when free construction-robot >= 6 do carry construction-robot 5 in @-105,139 --name steel-chest
on wire repeat 10m when stands rocket-silo >= 1 do game --file lua/hubwire.lua
on toss repeat 10m when stands rocket-silo >= 1 do game --file lua/toss.lua keep=16
on east1 repeat 30m when free firearm-magazine >= 500 do carry firearm-magazine 200 in @136,-63 --name steel-chest
on east2 repeat 4h when free gun-turret >= 6 do carry gun-turret 4 in @136,-63 --name steel-chest
on east3 repeat 4h when free construction-robot >= 6 do carry construction-robot 4 in @136,-63 --name steel-chest
on down repeat 5m when done sail do game --file lua/spider.lua drop platform=swift over=gleba aboard={{AB}} x=-36 y=-310 {{CAMP}}
on land repeat 3m when done sail do game --file spider.lua deploy surface=gleba x=-36 y=-310 radius=8 label=glider
{{ON}}
[
  when research planet-discovery-gleba
  {{made}}
  when have solid-fuel >= 350
  game --file lua/cargo.lua on=swift list=2 from=nauvis {{GOODS}}
  sail: game --file lua/route.lua name=swift nauvis:loaded,firearm-magazine>1500 gleba:spidertron<1,quiet>1800
  save s12a
  when arrived glider
  {{land(1).replace("unit=g-1","unit=glider")}}
  save s12b
  at +1h
  save s12
  stop
]
end +600m
''',GOODS=GOODS,made=made,KEEP=KEEP,CAMP=CAMP,AB=AB,ON=ON.replace('UNIT','glider'),land=land)
    plan("gland",'''# bench: the landing on Gleba alone (the ship moved there by hand, its hold filled free)
from bland
on down repeat 5m when stands radar < 2 do game --file lua/spider.lua drop platform=swift over=gleba aboard={{AB}} x=-36 y=-310 {{CAMP}}
on land repeat 3m when stands radar < 2 do game --file spider.lua deploy surface=gleba x=-36 y=-310 radius=8 label=scout
{{ON}}
[
  game --file lua/gbland.lua {{add(CAMP,CAMPB,CAMPC,CAMPD,LATER,"firearm-magazine=600")}}
  when arrived scout
  {{land(1)}}
  save gland2
  at +40m
  stop
]
end +4h
''',CAMP=CAMP,add=add,CAMPB=CAMPB,CAMPC=CAMPC,CAMPD=CAMPD,LATER=LATER,AB=AB,ON=ON.replace('UNIT','scout'),land=land)
