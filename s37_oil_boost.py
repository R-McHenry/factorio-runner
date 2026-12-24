"""Stage 37: crude is the tight supply (7 southern wells give about 33/s, 3 at home 6/s, a refinery wants 20/s).
Beacons with speed modules at the wells, productivity modules in refineries, crackers, plastic and the circuits after them."""
from s36_robot_road import *
from s28_more_trains import new_train, go_group
def boost_shop():
    """home pods: beacons at (60.5,3.5) and productivity modules at (48.5,9.5)"""
    print(also(57, 3, copper_cable=40, advanced_circuit=40), want(48, 12, advanced_circuit=30))
    return recipe(60.5, 3.5, "beacon", 60.5, 1.5, 4), recipe(48.5, 9.5, "productivity-module", 50.5, 9.5, 30)
def hands_of(x, y):
    """the hands that touch the machine at x,y"""
    return jl(f"R={{}} for _,e in pairs(S.find_entities_filtered{{type='inserter',position={{{x},{y}}},radius=4}}) do R[#R+1]={{e.position.x,e.position.y,e.pickup_position.x,e.pickup_position.y,e.drop_position.x,e.drop_position.y,e.status}} end")
def wells():
    return jl("R={} for _,e in pairs(S.find_entities_filtered{name='pumpjack',area={{150,220},{210,260}}}) do local o=e.mining_target R[#R+1]={e.position.x,e.position.y,math.floor(o.amount/3000)} end")
def beacon_spots(n=3, box=(162, 228, 198, 250)):
    """greedy: the free 3x3 places whose reach (3 tiles past the edge) covers most yield"""
    W = [tuple(v) for v in wells()]; free = jl(f"R={{}} for x={box[0]},{box[2]} do for y={box[1]},{box[3]} do if S.can_place_entity{{name='beacon',position={{x+.5,y+.5}},force=F,build_check_type=defines.build_check_type.manual}} then R[#R+1]={{x+.5,y+.5}} end end end")
    got, hits = [], {w: 0 for w in W}
    for _ in range(n):
        def worth(q): return sum(w[2]*.3/math.sqrt(1) * (1/ (1+hits[w])) for w in W if abs(w[0]-q[0]) <= 6 and abs(w[1]-q[1]) <= 6)
        F_ = [tuple(q) for q in free if all(abs(q[0]-g[0]) >= 3 or abs(q[1]-g[1]) >= 3 for g in got)]
        if not F_: break
        b = max(F_, key=worth); got.append(b)
        for w in W:
            if abs(w[0]-b[0]) <= 6 and abs(w[1]-b[1]) <= 6: hits[w] += 1
    return got, hits
def coal_first():
    """coal trains get into a full smelter before the ore trains: both iron smelters stood dark for ~40 minutes, their platforms always taken by ore"""
    return lua("local n=0 for _,t in pairs(game.train_manager.get_trains{}) do local s=t.get_schedule() if s.group=='Coal' or s.group=='Coal 2' then s.priority=100 n=n+1 end end P(n)")
def iron_coal():
    """a coal train of its own for the two iron smelters"""
    p = new_train("Coal 3", "coal", "Coal mine", "Fe smelter 2", c=-145); return p
def iron_coal_go():
    print(go_group("Coal 3", "coal"))
    return calls("Coal 3", [("Coal mine", "full", 120), ("Fe smelter 2", "empty", 60), ("Fe smelter", "empty", 60)], "Coal mine")
