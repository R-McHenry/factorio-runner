"""A smelter's two wagons feed a furnace pair each; when one side's chests stand full and the other's empty, robots carry across: the full side's chests become providers, the empty side's requesters.
balance.py i,j SIDE ITEM ...   (requests 800 a chest)"""
import sys; sys.path[:0]=['challenge/lib','challenge','.']
from city import *; from g import main; import json, os
def sides(g, c, side, item):
    b=PLAN[c][1](*c); w,inn=b.cells(side); dx,dy=VEC[inn]; r=[]
    for cs in w:
        q=[b.c(x+dx,y+dy) for x,y in cs]
        r.append((q,json.loads(g.lua("local s=game.surfaces.nauvis local o={} for _,c in pairs(helpers.json_to_table('%s')) do local e=s.find_entities_filtered{position={c[1]+.5,c[2]+.5},type={'container','logistic-container'}}[1] o[#o+1]={e and e.name or 'none',e and e.get_inventory(1).get_item_count('%s') or 0} end rcon.print(helpers.table_to_json(o))"%(json.dumps(q),item)))))
    return r
def req(item,n): return dict(sections=[dict(index=1,filters=[dict(index=1,name=item,quality='normal',comparator='=',count=n)])])
def balance(g, c, side, item, n=800):
    a,b=sides(g,c,side,item); sa,sb=sum(v for _,v in a[1]),sum(v for _,v in b[1]); full_,low=(a,b) if sa>sb else (b,a)
    if any(k=='requester-chest' for k,_ in low[1]+full_[1]): return f'{c} done already {sa} {sb}'
    return f'{c} {item} {sa}/{sb}: '+order(g, full_[0], 'passive-provider-chest')+' '+want(g, low[0], item, n)
def order(g, cells, kind):
    return g.lua("local s=game.surfaces.nauvis local n=0 for _,c in pairs(helpers.json_to_table('%s')) do local e=s.find_entities_filtered{position={c[1]+.5,c[2]+.5},type={'container','logistic-container'}}[1] if e and e.name~='%s' and e.order_upgrade{target='%s',force='player'} then n=n+1 end end rcon.print(n..' to %s')"%(json.dumps(cells),kind,kind,kind)).strip()
F='challenge/requests.json'
def want(g, cells, item, n):
    """requester chests at these cells; what they ask for is kept in requests.json and set when they stand (`ask`)"""
    R=json.load(open(F)) if os.path.exists(F) else []
    R=[r for r in R if [r[0],r[1]] not in [list(c) for c in cells]]+[[x,y,item,n] for x,y in cells]; json.dump(R,open(F,'w')); return order(g,cells,'requester-chest')
def ask(g):
    if not os.path.exists(F): return ''
    return g.lua("""local s=game.surfaces.nauvis local a,b=0,0 for _,r in pairs(helpers.json_to_table('%s')) do local e=s.find_entities_filtered{position={r[1]+.5,r[2]+.5},name='requester-chest'}[1] if e then b=b+1 local p=e.get_requester_point() local q=p.get_section(1) or p.add_section() local f=q.filters[1] if not (f and f.value and f.value.name==r[3] and f.min==r[4]) then q.set_slot(1,{value={type='item',name=r[3],quality='normal',comparator='='},min=r[4]}) a=a+1 end end end rcon.print('requests: '..b..' chests stand, '..a..' set')"""%json.dumps(json.load(open(F)))).strip()
def fill(g, c, side, k, item, n):
    """the chests of one wagon (0 front, 1 rear) at a block's station ask the robots for its item as well"""
    return f'{c} {side}{k} {item}: '+want(g, sides(g,c,side,item)[k][0], item, n)
if __name__=='__main__':
    g=main(); a=sys.argv[1:]
    if a and a[0]=='fill':
        for q,s_,k,i,n in zip(a[1::5],a[2::5],a[3::5],a[4::5],a[5::5]): print(fill(g,tuple(map(int,q.split(','))),s_,int(k),i,int(n)))
        a=[]
    if a==['ask']: print(ask(g)); a=[]
    for q,s,i in zip(a[::3],a[1::3],a[2::3]):
        c=tuple(map(int,q.split(',')))
        if i.endswith('?'): r=sides(g,c,s,i[:-1]); print(c,s,[[v for _,v in z[1]] for z in r],r[0][1][0][0],r[1][1][0][0])
        else: print(balance(g,c,s,i))
