"""said.py PLAN [folder] [grep]: what the Lua lines of a play answered, the last 30"""
import json,sys
F=sys.argv[2] if len(sys.argv)>2 else 'main'; G=sys.argv[3] if len(sys.argv)>3 else ''
o=[]
for l in open('../.game/%s/plays/%s.jsonl'%(F,sys.argv[1])):
    try: r=json.loads(l)
    except ValueError: continue
    if not isinstance(r,dict) or r.get('row')!='action': continue
    w=r['words']
    if 'beat.lua' in w or not (G in w): continue
    c=r.get('changed') or {}; c=c if isinstance(c,dict) else {}
    o.append('%.1f %s => %s %s'%((r.get('started') or 0)/3600,w[:80],str(c.get('lines') or '')[:330],str(c.get('findings') or '')[:300]))
print('\n'.join(o[-30:]))
