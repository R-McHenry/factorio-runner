"""Trains as blueprints: one locomotive, two wagons, a schedule of station names, coal by an interrupt at the stop 'Fuel'."""
from bp import *; from grid import *
W_ITEM=[{'type':'full'}]
def rec(st, kind, wait): return dict(station=st, wait_conditions=wait)
FULL=[dict(type='full',compare_type='and')]; EMPTY=[dict(type='empty',compare_type='and'),dict(type='inactivity',compare_type='or',ticks=900)]      # or nothing moved for 15 s: the chests are full, so the stop is given free
def full(item, n=400, sec=120):      # full, or two minutes gone and something aboard
    return FULL+[dict(type='time',compare_type='or',ticks=sec*60),dict(type='item_count',compare_type='and',condition=dict(first_signal=dict(name=item,type='item'),comparator='>=',constant=n))]
def loaded(item, n): return [dict(type='item_count',compare_type='and',condition=dict(first_signal=dict(name=item,type='item'),comparator='>=',constant=n))]
FUEL=dict(name='Fuel',conditions=[dict(type='fuel_item_count_any',compare_type='and',condition=dict(first_signal=dict(name='coal'),constant=30,comparator='<'))],targets=[dict(station='Fuel',wait_conditions=[dict(type='fuel_full',compare_type='and')])],inside_interrupt=False)
PARK=dict(name='Park',conditions=[dict(type='destination_full_or_no_path',compare_type='and')],targets=[dict(station='Depot',wait_conditions=[dict(type='time',compare_type='and',ticks=900)])],inside_interrupt=False)
def train(g_seg, side, stops, group, filters=None, coal=100):
    """a train standing at the platform of a street's siding: g_seg Seg, side; stops [(name, waits)]; filters: an item for each wagon"""
    L=Layout(); d=g_seg.d; o=d/16
    n=[]
    for k,(name,a) in enumerate((('locomotive',STOP-3),('cargo-wagon',STOP-10),('cargo-wagon',STOP-17))):
        x,y=g_seg.at(a,OFF*side); kw={}
        if k==0: kw=dict(items=[dict(id=dict(name='coal'),items=dict(in_inventory=[dict(inventory=1,stack=i,count=min(50,coal-50*i)) for i in range((coal+49)//50)]))])
        elif filters: kw=dict(inventory=dict(filters=[dict(index=i+1,name=filters[k-1],quality='normal',comparator='=') for i in range(40)]))
        n.append(L.add(name,x,y,0,w=0,orientation=o,**kw)['entity_number'])
    xt=dict(stock_connections=[dict(stock=n[0],back=n[1]),dict(stock=n[1],front=n[0],back=n[2]),dict(stock=n[2],front=n[1])],
        schedules=[dict(locomotives=[n[0]],schedule=dict(records=[dict(station=s,wait_conditions=w) for s,w in stops],group=group,interrupts=[FUEL,PARK]))])
    return L,xt
