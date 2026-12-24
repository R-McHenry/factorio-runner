"""python rec.py NAME...: recipes from the toolkit's catalog, one a line"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fk.api import Catalog
C=Catalog.load()
for q in sys.argv[1:]:
    try: r=C.recipe(q)
    except Exception as e: print(q,"-",e); continue
    f=lambda k:", ".join(f"{i.get('amount',i.get('amount_min'))}{'@'+str(i['probability']) if i.get('probability',1)<1 else ''} {i['name']}" for i in r.get(k) or r.get('results') or [])
    print(q,r.get('energy') or r.get('energy_required') or r.get('time'),r.get('category') or r.get('categories'),":",f("ingredients"),"=>",f("products"))
