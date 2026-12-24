"""Names what the plans make or place before its technology is in any research line. python techcheck.py"""
import re,glob,os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(H))
from fk.api import technologies
T=technologies(); un={}
for n,t in T.items():
    for r in t.unlocks: un.setdefault(r,[]).append(n)
KIT={"assembling-machine-1","fast-inserter","heat-exchanger","heat-pipe","firearm-magazine","medium-electric-pole","nuclear-reactor","requester-chest","roboport","solar-panel","steam-turbine","storage-chest","passive-provider-chest","underground-belt","offshore-pump"}   # the kit holds these; what the MALL makes of them is still named below
known={"steam-power","electronics"}
def add(n):
    if n in known or n not in T: return
    known.add(n)
    for p in T[n].prerequisites: add(p)
for f in sorted(glob.glob(H+"/s[0-9]*.plan")):
    src="\n".join(l.split('#')[0] for l in open(f))
    for m in re.finditer(r"(?:^\s*|do )research ((?:[a-z0-9-]+ ?)+)$",src,re.M):
        for n in m.group(1).split():
            if n not in T and not re.sub(r"-\d+$","",n) in {re.sub(r"-\d+$","",x) for x in T}: print(os.path.basename(f),"no technology",n)
            add(n)
    for r in set(re.findall(r'recipe @19,31 \S+ (\S+)',src)):
        if r in un and not known&set(un[r]): print(os.path.basename(f),'MALL',r,'needs',' or '.join(un[r]))
    want=set(re.findall(r"recipe @\S+ \S+ (\S+)",src))
    for p in re.findall(r"paste (out/\S+\.fkp)",src): 
        t=open(H+"/"+p).read(); want|=set(re.findall(r"recipe=(\S+)",t))|set(re.findall(r"^e \S+ (\S+)",t,re.M))
    for r in sorted(want):
        if r in un and not known&set(un[r]) and r not in KIT: print(os.path.basename(f),r,"needs"," or ".join(un[r]))
