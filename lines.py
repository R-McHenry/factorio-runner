"""what the game scripts of a play printed: python lines.py PLAN [last n] [contains] (G=folder)"""
import json,os,sys
R=[]
for l in open('../.game/%s/plays/%s.jsonl'%(os.environ.get('G','main'),sys.argv[1])):
    d=json.loads(l); c=d.get('changed')
    if isinstance(c,dict):
        t=' / '.join(map(str,c.get('lines') or [])); f=' ! '.join(x['msg'] for x in c.get('findings') or [])
        if (t or f) and (len(sys.argv)<4 or sys.argv[3] in d['words']+t): R.append('%.1f %s: %s %s'%(d['started']/3600,d['words'][:60],t[:700],('REFUSED '+f[:300]) if f else ''))
print('\n'.join(R[-int(sys.argv[2]):] if len(sys.argv)>2 else R))
