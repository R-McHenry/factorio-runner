import json,re,sys,os
p=None;n=int(sys.argv[2]) if len(sys.argv)>2 else 6;o=[]
for l in open('../.game/%s/plays/%s.jsonl'%(os.environ.get('G','main'),sys.argv[1])):
    m=re.search(r'"tick": (\d+)',l); k=re.search(r'"kills": (\{[^}]*\})',l); i=re.search(r'"lost": (\{[^}]*\})',l)
    if i and i[1]!=p: o.append('%s %s LOST %s'%(m and int(m[1])//3600,k[1] if k else '',i[1])); p=i[1]
print('\n'.join(x[:330] for x in o[-n:]))
