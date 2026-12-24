"""eaters.py SECONDS ITEM...: who eats ITEM, by recipe and side, over a stretch of real time (per game minute)"""
import json,subprocess,sys,time
def shot():
    t=subprocess.run([sys.executable,'-m','fk','game','--sim','--folder','.game/main','--file','challenge/lua/crafts.lua'],capture_output=True,text=True).stdout
    return json.loads(t[t.index('{'):])
a=shot(); time.sleep(int(sys.argv[1])); b=shot(); m=(b['t']-a['t'])/3600; print('minutes',round(m,1))
for it in sys.argv[2:]:
    L=[]
    for k,t in b['r'].items():
        if it in t['i']:
            d=(t['d']-a['r'].get(k,{'d':0})['d'])/m; L.append((d*t['i'][it],d,k,t['w'],t['n']))
    print('==',it,round(sum(x[0] for x in L)))
    for x in sorted(L,reverse=True)[:14]:
        if x[0]>0: print('  %.0f by %s %.1f/min (%d of %d at work)'%(x[0],x[2],x[1],x[3],x[4]))
