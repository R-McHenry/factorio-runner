"""techs.py GOAL [DONE...]: what is still to research for GOAL, in order, with packs"""
import json,sys,glob
P=__file__.rsplit("/",1)[0]+"/pack"
import os
for f in os.listdir(P):
    if "research" in f or "tech" in f: d=json.load(open(P+"/"+f)); break
print(f, type(d), list(d)[:5]) if len(sys.argv)<2 else None
if len(sys.argv)<2: print(json.dumps(d)[:600])
