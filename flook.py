import json,os,sys
R=[l for l in open('../.game/%s/plays/%s.jsonl'%(os.environ.get('G','main'),sys.argv[1])) if 'stored ' in l and 'solar ' in l]
for l in R[-int(sys.argv[2]):]:
    d=json.loads(l); print(d['started']//3600)
    def f(o):
        if isinstance(o,str):
            if 'stored ' in o or 'net ' in o or ':working' in o: print(' ',o)
        elif isinstance(o,dict): [f(v) for v in o.values()]
        elif isinstance(o,list): [f(v) for v in o]
    f(d['changed'])
