"""Black start by an island: only the solar panels, one line of poles and the steam block's own poles stay joined; every other
wire is pulled (as a player does with the wire tool) and put back afterwards.  python challenge/island.py cut | join"""
from cluster import *; from g import *; import sys, json, collections
F='/tmp/cuts.json'
g=main()
W=json.loads(g.lua("""local s=game.surfaces.nauvis local P,E={},{} for _,p in pairs(s.find_entities_filtered{type='electric-pole',force='player'}) do P[#P+1]={p.unit_number,p.position.x,p.position.y} for _,c in pairs(p.get_wire_connector(5,true).connections) do local o=c.target.owner if o.unit_number>p.unit_number then E[#E+1]={p.unit_number,o.unit_number} end end end rcon.print(helpers.table_to_json({P=P,E=E}))"""))
pos={p[0]:(p[1],p[2]) for p in W['P']}; adj=collections.defaultdict(set)
for a,b in W['E']: adj[a].add(b); adj[b].add(a)
def do(pairs,verb):
    for k in range(0,len(pairs),200):
        g.lua("local s=game.surfaces.nauvis local function p(a) return s.find_entities_filtered{type='electric-pole',position=a}[1].get_wire_connector(5,true) end for _,c in pairs(helpers.json_to_table('%s')) do p(c[1]).%s(p(c[2])) end"%(json.dumps([[pos[a],pos[b]] for a,b in pairs[k:k+200]]) if pairs and not isinstance(pairs[0][0],list) else json.dumps(pairs[k:k+200]),verb))
if sys.argv[1]=='cut':
    ports=json.loads(g.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='roboport',force='player'}) do o[#o+1]={e.position.x,e.position.y} end rcon.print(helpers.table_to_json(o))"))
    def feeds(u): x,y=pos[u]; return any(abs(x-a)<5.5 and abs(y-b)<5.5 for a,b in ports)
    start=next(u for u,p in pos.items() if p==(10.5,18.5)); solar={u for u,p in pos.items() if p in((10.5,18.5),(10.5,19.5),(14.5,18.5))}
    R={u for u,(x,y) in pos.items() if 140<x<231 and -92<y<-2}
    def whole(S):
        a=next(iter(S)); seen={a}; st=[a]
        while st:
            for v in adj[st.pop()]:
                if v in S and v not in seen: seen.add(v); st.append(v)
        return len(seen)==len(S)
    def comp(a):
        seen={a}; st=[a]
        while st:
            for v in adj[st.pop()]:
                if v in R and v not in seen: seen.add(v); st.append(v)
        return seen
    print('pieces',sorted((len(comp(u)) for u in {min(comp(u)) for u in R}),reverse=True)); R=comp(min(R,key=lambda u:abs(pos[u][0]-176)+abs(pos[u][1]+88)))
    print('steam poles',len(R),'one piece',whole(R))
    for u in sorted(R):
        if feeds(u) and whole(R-{u}): R.discard(u)
    print('port poles kept',[pos[u] for u in R if feeds(u)])
    prev={start:None}; q=collections.deque([start]); end=None
    while q:
        u=q.popleft()
        if u in R: end=u; break
        for v in adj[u]:
            if v not in prev: prev[v]=u; q.append(v)
    path=[]; u=end
    while u is not None: path.append(u); u=prev[u]
    keep=set(path)|solar|R; K={frozenset(e) for e in zip(path,path[1:])}
    ok=lambda a,b: (a in R and b in R) or (a in solar and b in solar) or frozenset((a,b)) in K
    cut=[(a,b) for a,b in W['E'] if (a in keep or b in keep) and not ok(a,b)]
    json.dump([[pos[a],pos[b]] for a,b in cut],open(F,'w')); do(cut,'disconnect_from'); print('path',len(path),'feeding ports',[pos[u] for u in path if feeds(u)],'cut',len(cut))
else:
    c=json.load(open(F)); do(c,'connect_to'); print('joined',len(c))
