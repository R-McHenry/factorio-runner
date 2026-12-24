"""The northern outpost: a robot network of its own behind the nests, fed over one long hand (GATE)."""
from bench import *
from base import GATE, PN
class North:
    def __init__(s,g,st=None): s.g=g; s.st=st; s.a=GATE; s.b=(GATE[0],GATE[1]-4)
    def _in(s,c):
        return dict(s.g.js(f"local e=s.find_entities_filtered{{position={{{c[0]}+0.5,{c[1]}+0.5}},type={{'container','logistic-container'}}}}[1] local o={{}} for _,q in pairs(e and e.get_inventory(1).get_contents() or {{}}) do o[q.name]=q.count end rcon.print(helpers.table_to_json({{c=o}}))")['c'] or {})
    def stock(s): return s._in(s.b)
    def all(s):
        o=s.stock()
        for k,v in s._in(s.a).items(): o[k]=o.get(k,0)+v
        return o
    def send(s,items):
        g=s.g; k=0
        for i,n in items.items():
            while n>0:
                m=min(n,STACK[i]); g.carry(i,m,*s.a,slot=k); k+=1; n-=m
        for _ in range(40):
            g.run(5); s.st and s.st()
            if not s._in(s.a) and g.lua(f"rcon.print(#s.find_entities_filtered{{type='item-request-proxy',position={{{s.a[0]}+0.5,{s.a[1]}+0.5}}}})")=='0': return True
        g.say('  gate slow; left',s._in(s.a)); return False
    def settle(s,n):
        """n construction robots: out of the base's ports, into the north's first"""
        g=s.g; left=n
        for _ in range(40):
            if left<=0: break
            left-=int(g.lua(f"local left={left} local got=0 for _,e in pairs(s.find_entities_filtered{{name='roboport',force=f}}) do if left>0 and e.position.y>-100 then local i=e.get_inventory(defines.inventory.roboport_robot) local r={{}} for k=1,#i do if left>0 and i[k].valid_for_read and i[k].name=='construction-robot' then local c=math.min(left,i[k].count) r[#r+1]={{inventory=defines.inventory.roboport_robot,stack=k-1,count=c}} left=left-c got=got+c end end if #r>0 and #s.find_entities_filtered{{type='item-request-proxy',position=e.position}}==0 then s.create_entity{{name='item-request-proxy',position=e.position,force=f,target=e,modules={{}},removal_plan={{{{id={{name='construction-robot'}},items={{in_inventory=r}}}}}}}} else for _,q in pairs(r) do left=left+q.count got=got-q.count end end end end rcon.print(got)"))
            g.run(20)
        g.run(30); have=g.stock().get('construction-robot',0); print('robots out',have)
        g.carry('construction-robot',min(50,have),PN[1][0]-1,PN[1][1]-1)
        for _ in range(20):
            g.run(5)
            if int(g.lua(f"rcon.print(s.find_entity('roboport',{{{PN[1][0]},{PN[1][1]}}}).get_inventory(defines.inventory.roboport_robot).get_item_count('construction-robot'))"))>=min(50,have)-2: break
