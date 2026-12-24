import json,os,sys
R=[l for l in open('../.game/%s/plays/%s.jsonl'%(os.environ.get('G','main'),sys.argv[1])) if 'hold ' in l and 'platform-' in l]
for l in R[-int(sys.argv[2]):]:
    d=json.loads(l)
    def f(o):
        if isinstance(o,str):
            if 'hold ' in o: print(d.get('tick',0)//3600,o,'\n')
        elif isinstance(o,dict): [f(v) for v in o.values()]
        elif isinstance(o,list): [f(v) for v in o]
    f(d)
