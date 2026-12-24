"""Black start of the steam block: robots carry coal into the boilers by an order laid over them.  python challenge/boil.py COAL_EACH [EVERY_NTH]"""
from step import *
g=main(); n=int(sys.argv[1]); nth=int(sys.argv[2]) if len(sys.argv)>2 else 1
b=PLAN[(0,0)][1](0,0); L=Layout(); k=0
for e in b.L.ents:
    if e['name']=='boiler':
        k+=1
        if k%nth: continue
        f=dict(e); f['items']=[dict(id=dict(name='coal'),items=dict(in_inventory=[dict(inventory=1,stack=0,count=n)]))]; L.ents.append(f); f['entity_number']=len(L.ents)
print(L.paste(g))
