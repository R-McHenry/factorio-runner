import json,sys,os
R={r['name']:r for r in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/pack/catalog.json'))['recipes']}
for n in sys.argv[1:]:
    r=R[n]; print(n,r['energy'],r['category'],{i['name']:i['amount'] for i in r['ingredients']},'->',{i['name']:i['amount'] for i in r['products']})
