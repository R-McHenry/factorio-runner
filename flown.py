"""flown.py [folder] [plan]: what a bench flight's looks said, a line each"""
import json,sys
F=sys.argv[1] if len(sys.argv)>1 else 'eye'; P=sys.argv[2] if len(sys.argv)>2 else 'flight'
for l in open('../.game/%s/plays/%s.jsonl'%(F,P)):
    try: r=json.loads(l)
    except ValueError: continue
    if isinstance(r,dict) and r.get('row')=='action' and 'shipsee' in r['words']:
        L='\n'.join(r['changed']['lines']).split('\n'); print('%.0f'%(r['started']/3600), L[0][:60], ' ', [x[:200] for x in L if x.startswith('ghosts')], [x[:60] for x in L if 'thruster ' in x][:1])
