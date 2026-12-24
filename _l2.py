import pickle,sys
from run import *; import power
no=pickle.load(open("/tmp/no.pkl","rb"))
for name,pts in {"x18":[(18,-12),(18,150),(159,150),(159,230)],"x18b":[(18,-12),(18,-3),(62,-3),(62,120),(159,120),(159,230)],"c":[(18,-12),(18,-3),(74,-3),(74,110),(158,110),(158,230)],"d":[(18,-12),(18,-3),(64,-3),(64,100),(150,100),(150,230),(159,230)]}.items():
    S=Sheet2()
    try: power.deep(S,no,*pts); print(name, S.bill())
    except SystemExit as e: print(name,e)
