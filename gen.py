"""My own pieces, written straight to .fkp files (no router). See NOTES.md, "The wheel".
A wheel is one requester chest with up to four machines round it; neighbours can hand goods straight on; outputs go to
chests at the outer corners. Every output hand has a stock limit (logistic condition)."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))
PF=H+"/out/poles.json"; WF=H+"/out/wires.json"
FURN={"stone-furnace","steel-furnace"}
def filt(name,q="normal",i=1): 
    d={"index":i,"name":name}
    if name.endswith("+"): d.update(name=name[:-1],quality="normal",comparator=">")      # "steel-plate+": anything better than normal
    elif q!="normal": d.update(quality=q,comparator="=")
    return d
def sig(n):
    """a signal, "NAME@QUALITY" as well"""
    a,_,q=n.partition("@"); return {"name":a,"type":"item",**({"quality":q} if q else {})}
class L:
    def __init__(s,name): s.name=name;s.e=[];s.poles=[];s.w=[];s.n=0;s.occ={}
    def add(s,n,x,y,d="",**kw):
        s.n+=1;k=f"{s.name}/{s.n}"
        a=" ".join(f"{q}={v}" if not isinstance(v,(dict,list)) else f"{q}='{json.dumps(v,separators=(',',':'))}'" for q,v in kw.items())
        s.e.append(f"e {k} {n} {x},{y} {d} {a}".replace("  "," ").rstrip()); 
        if "pole" in n or n=="substation": s.poles.append((k,x,y,n))
        return k
    def pole(s,x,y,n="medium-electric-pole"): return s.add(n,x,y)
    def req(s,x,y,items,**kw):
        f=[{"comparator":"=","count":c,"index":i+1,"name":n.split("@")[0],"quality":(n.split("@")+["normal"])[1]} for i,(n,c) in enumerate(items.items())]
        return s.add("requester-chest",x,y,request_filters={"sections":[{"filters":f,"index":1}]},**kw)
    def hand(s,x,y,d,limit=None,kind="inserter",only=None,**kw):
        if limit: kw.update(connect_to_logistic_network="true",logistic_condition={"comparator":"<","constant":limit[1],"first_signal":sig(limit[0])})
        if only: kw.update(filters=[filt(n,i=i+1) for i,n in enumerate(only)],use_filters="true")
        return s.add(kind,x,y,d,**kw)
    def belt(s,cells_from,to,kind="transport-belt"):
        (x,y),(X,Y)=cells_from,to
        dx=(X>x)-(X<x);dy=(Y>y)-(Y<y);d={(1,0):"E",(-1,0):"W",(0,1):"S",(0,-1):"N"}[(dx,dy)]
        while True:
            s.add(kind,x,y,d)
            if (x,y)==(X,Y):break
            x+=dx;y+=dy
    def raw(s): open(f"{H}/out/{s.name}.fkp","w").write(f"fkp 3 {s.name}\n"+"\n".join(s.e)+"\n")
    def power_check(s,stand):
        """names every electric piece no pole's square touches"""
        R={"medium-electric-pole":3.5,"small-electric-pole":2.5,"big-electric-pole":2,"substation":9}
        ps=[(x,y,n) for x,y,n in stand]+[(p[1],p[2],p[3]) for p in s.poles]
        for ln in s.e:
            t=ln.split();n=t[2];x,y=map(int,t[3].split(","))
            if "inserter" in n: h=.5
            elif n in("roboport",): h=2
            elif "assembling" in n or n in("lab","electric-mining-drill","electric-furnace","chemical-plant","centrifuge"): h=1.5
            elif n=="oil-refinery": h=2.5
            else: continue
            if not any(abs(px-x)<R[pn]+h and abs(py-y)<R[pn]+h for px,py,pn in ps): print(s.name,"NO POWER",n,(x,y))
    def save(s,reach={"medium-electric-pole":9,"small-electric-pole":7.5,"big-electric-pole":32,"substation":18}):
        stand=[tuple(p) for p in json.load(open(PF))] if os.path.exists(PF) else []
        seen={(p[0],p[1]) for p in stand}
        new=[p for p in s.poles if (p[1],p[2]) not in seen]
        # poles that stand already are not laid again
        for p in s.poles:
            if (p[1],p[2]) in seen: s.e=[e for e in s.e if e.split()[1]!=p[0]]
        wires=[tuple(map(tuple,w)) for w in json.load(open(WF))] if os.path.exists(WF) else []; fresh=[]
        # join: grow a tree from what stands
        tree=[(None,x,y,n) for x,y,n in stand]; todo=list(new); used={}
        lines=[]
        if not tree and todo: tree=[todo.pop(0)]
        while todo:
            best=None
            for p in todo:
                for q in tree:
                    dd=math.dist(p[1:3],q[1:3])
                    if dd<=min(reach[p[3]],reach[q[3]]) and (best is None or dd<best[0]): best=(dd,p,q)
            if not best: print(s.name,"POLES NOT JOINED",[(p[1],p[2]) for p in todo]);break
            _,p,q=best;todo.remove(p);tree.append(p)
            if q[0] is None:
                if (q[1],q[2]) not in used: used[(q[1],q[2])]=s.add(q[3],q[1],q[2]) 
                qk=used[(q[1],q[2])]
            else: qk=q[0]
            lines.append(f"w 0 copper {p[0]} {qk}"); fresh.append((p[1:3],q[1:3]))
        # a paste cuts any wire between two listed poles that the file leaves out, so the standing ones are said again
        for a,b in wires:
            if a in used and b in used: lines.append(f"w 0 copper {used[a]} {used[b]}")
        json.dump(wires+[(tuple(a),tuple(b)) for a,b in fresh],open(WF,"w"))
        s.power_check(stand)
        open(f"{H}/out/{s.name}.fkp","w").write(f"fkp 3 {s.name}\n"+"\n".join(s.e+lines)+"\n")
        json.dump(stand+[(p[1],p[2],p[3]) for p in new],open(PF,"w"))
# arms: centre of a 3x3 machine; centre key of a 2x2 (its higher cell); arm hand; its pick-up side
ARM={"E":((3,-1),(3,0),(1,0),"W"),"S":((1,3),(1,3),(0,1),"N"),"W":((-3,1),(-2,1),(-1,0),"E"),"N":((-1,-3),(0,-2),(0,-1),"S")}
# hand-over between neighbours: cell, pick-up side
GIVE={"NE":((1,-2),"W"),"EN":((1,-2),"E"),"ES":((2,1),"N"),"SE":((2,1),"S"),"SW":((-1,2),"E"),"WS":((-1,2),"W"),"WN":((-2,-1),"S"),"NW":((-2,-1),"N")}
# output: machine and corner -> hand cell, pick-up side, chest
OUT={"Ea":((4,1),"N",(4,2)),"Sa":((3,2),"W",(4,2)),"Wb":((-4,-1),"S",(-4,-2)),"Nb":((-3,-2),"E",(-4,-2)),
     "Nc":((1,-4),"W",(2,-4)),"Ec":((2,-3),"S",(2,-4)),"Sd":((-1,4),"E",(-2,4)),"Wd":((-2,3),"N",(-2,4))}
# the same for 2x2 furnaces, one cell nearer
FOUT={"Ea":((3,1),"N",(3,2)),"Sa":((2,2),"W",(3,2)),"Wb":((-3,-1),"S",(-3,-2)),"Nb":((-2,-2),"E",(-3,-2))}
def wheel(l,cx,cy,req,arms,give=(),out={},chest="storage-chest",feed="inserter",nofeed=(),poles=True,only={}):
    """arms {side:(machine,recipe)}; out {'Ea':(item,limit)}"""
    if req is not None: l.req(cx,cy,req)
    for a,(m,r) in arms.items():
        c=ARM[a][1 if m in FURN else 0]
        kw={"recipe":r} if r else {}
        l.add(m,cx+c[0],cy+c[1],**kw)
        if a not in nofeed: l.hand(cx+ARM[a][2][0],cy+ARM[a][2][1],ARM[a][3],kind=feed,only=only.get(a))
    for g in give:
        (x,y),d=GIVE[g]; l.hand(cx+x,cy+y,d)
    seen=set()
    for o,lim in out.items():
        (x,y),d,c=(FOUT if arms[o[0]][0] in FURN else OUT)[o]; l.hand(cx+x,cy+y,d,limit=lim)
        if c not in seen: seen.add(c); l.add(chest,cx+c[0],cy+c[1])
    if poles: l.pole(cx+1,cy+1); l.pole(cx-1,cy-1)
def swap(cx,cy,arm,machine,recipe,kind="inserter",hands=()):
    """plan lines that change an arm's recipe: the feed hand (and hand-overs) may hold what the new recipe does not take, so it is lifted and set again"""
    c=ARM[arm][0]; x,y=cx+ARM[arm][2][0],cy+ARM[arm][2][1]
    o=[f"decon {x},{y},{x},{y}",f"recipe @{cx+c[0]},{cy+c[1]} {machine} {recipe}","at +8s",f"paste {kind} @{x},{y} {ARM[arm][3]} ghosts"]
    if STAGE and STAGE>="s07b": o+=["at +1m",o[-1]]      # robots with much to do lift the old hand late: said twice
    return "\n  ".join(o)
def plan(name,src,**k):
    """a .plan from its text with {swap(...)} filled in"""
    import re
    open(f"{H}/{name}.plan","w").write(re.sub(r"\{\{(.+?)\}\}",lambda m:str(eval(m.group(1),globals(),k)),src))
DIRS={"N":(0,-1),"S":(0,1),"E":(1,0),"W":(-1,0)}
def pipes(l,*pts):
    """a run of pipe through the points, each cell laid once"""
    for (x,y),(X,Y) in zip(pts,pts[1:]):
        dx=(X>x)-(X<x);dy=(Y>y)-(Y<y)
        while True:
            if (x,y) not in l.occ: l.occ[(x,y)]="pipe"; l.add("pipe",x,y)
            if (x,y)==(X,Y): break
            x+=dx;y+=dy
def under(l,a,b):
    """a pair of pipe-to-ground, mouths away from each other"""
    (x,y),(X,Y)=a,b
    d="W" if X>x else "E" if X<x else "N" if Y>y else "S"
    o={"W":"E","E":"W","N":"S","S":"N"}[d]
    l.add("pipe-to-ground",x,y,d); l.add("pipe-to-ground",X,Y,o)
BASE={"copper-plate":40,"iron-plate":60,"iron-gear-wheel":20,"electronic-circuit":20}
_CAT=None
def ingredients(item):
    """what a recipe takes, from the game's own data"""
    global _CAT
    if _CAT is None:
        import sys
        sys.path.insert(0,os.path.dirname(H))
        from fk.api import Catalog
        _CAT=Catalog.load()
    return {i["name"]:i["amount"] for i in _CAT.recipe(item)["ingredients"] if i["type"]=="item"}
def asks(item,**extra):
    r={"copper-plate":40,"iron-plate":60}
    for n,a in ingredients(item).items(): r[n]=max(r.get(n,0),min(max(10,a*4),max(200,min(a,400))))
    r.update({k.replace("_","-"):v for k,v in extra.items()})
    return r
def mk(item,n,machine="assembling-machine-2",stop=None,hand=None,**extra):
    """plan lines: the mall's free arm (M1 S) makes an item until n are in store; its output hand stops there too"""
    hand=hand or ("fast-inserter" if STAGE and STAGE>="s08" else "inserter")
    nm=f"mk_{item}_{stop or n}"; l=L(nm); l.hand(21,30,"W",limit=(item,stop or n)); l.raw()
    return "request @18,28 requester-chest "+" ".join(f"{k}={v}" for k,v in asks(item,**extra).items())+"\n  "+swap(18,28,"S",machine,item,kind=hand)+f"\n  paste out/{nm}.fkp @0,0 ghosts\n  when have {item} >= {n}"
def again(item,n,**k):
    """mk, with the feed hand said once more after five minutes"""
    return mk(item,n,**k).replace("\n  when have","\n  at +5m\n  paste "+(k.get("hand") or "inserter")+" @18,29 N ghosts\n  when have")
# each stage starts from the registers the stage before it left, so a script may be run again
import sys,atexit,glob,re as _re,shutil
STAGE=_re.match(r"(s\d+[a-z]?)",os.path.basename(sys.argv[0] or ""))
if STAGE:
    STAGE=STAGE.group(1)
    before=sorted(p for p in glob.glob(H+"/out/after_*_poles.json") if os.path.basename(p)[6:-11]<STAGE)
    if before:
        shutil.copy(before[-1],PF); shutil.copy(before[-1].replace("poles","wires"),WF)
    @atexit.register
    def _keep():
        shutil.copy(PF,f"{H}/out/after_{STAGE}_poles.json"); shutil.copy(WF,f"{H}/out/after_{STAGE}_wires.json")

def cond(item,op,n): return {"comparator":op,"constant":n,"first_signal":{"name":item,"type":"item"}}
class Ship(L):
    """a platform: the hub is at 0,0 (cells -4..3); every hand joined by red wire to the hub's stock"""
    def __init__(s,name): super().__init__(name); s.red=[]
    def collector(s,x,y,d,chunks):
        """kept out of the .fkp: lua/collectors.lua lays it (its mouth must stay open space)"""
        s.coll=getattr(s,"coll",[])+[",".join([str(x),str(y),d]+list(chunks))]
    def coll_line(s,on): return f"game --file lua/collectors.lua on={on} "+" ".join(s.coll)
    def hub(s,x,y,d,only=None,when=None,kind="inserter"):
        kw={}
        if when: kw=dict(circuit_enabled="true",circuit_condition=cond(*when))
        k=s.hand(x,y,d,only=only,kind=kind,**kw)
        if when: s.red.append((k,x,y))
        return k
    def save(s):
        lines=[]; ps=[(k,x,y) for k,x,y,n in s.poles]
        tree=[ps[0]] if ps else []; todo=ps[1:]
        while todo:
            d,p,q=min((math.dist(p[1:],q[1:]),p,q) for p in todo for q in tree)
            if d>9: print(s.name,"POLES NOT JOINED",todo); break
            todo.remove(p); tree.append(p); lines.append(f"w 0 copper {p[0]} {q[0]}"); lines.append(f"w stock red {p[0]} {q[0]}")
        for k,x,y in s.red:
            d,q=min((math.dist((x,y),p[1:]),p[0]) for p in ps); lines.append(f"w stock red {k} {q}")
            if d>9: print("far wire",k)
        s.power_check([])
        open(f"{H}/out/{s.name}.fkp","w").write(f"fkp 3 {s.name}\n"+"\n".join(s.e+lines)+"\n")
