"""look.py PLAN [n]: the last n looks (lua/state.lua) a play recorded, with what it left undone."""
import json,sys,os
n=int(sys.argv[2]) if len(sys.argv)>2 else 1
R=[json.loads(l) for l in open('../.game/%s/plays/%s.jsonl'%(os.environ.get('G','main'),sys.argv[1]))]
S=[r for r in R if r.get('row')=='action' and 'state.lua' in r.get('words','')]
for r in S[-n:]: print('\n'.join(x[:1500] for x in r['changed']['lines'])); print()
for r in R:
    if r.get('row')=='action' and 'crawl' not in r['words'] and 'bar.lua' not in r['words'] and 'carry' not in r['words'] and 'state.lua' not in r['words']: print('%.1fm'%(r['started']/3600), r['words'][:90], str(((r.get('changed') or {}).get('findings')) or '')[:250])
    if r.get('row')=='undone': print(r['text'][:250])
