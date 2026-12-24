"""Layout library: a world of tiles, machines placed by their top-left tile, a belt and a pipe router, poles.
Pure layout; game.py talks to the game."""
import json, heapq, os, sys
from collections import defaultdict
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
if ROOT not in sys.path: sys.path.insert(0,ROOT)
from fk.api import read_terrain
SIZE=json.load(open(HERE+'/data/size.json')); STACK=json.load(open(HERE+'/data/stack.json')); REC=json.load(open(HERE+'/data/recipes.json')); TECH=json.load(open(HERE+'/data/tech.json'))
N,E,S,W=0,4,8,12
V={N:(0,-1),E:(1,0),S:(0,1),W:(-1,0)}
opp=lambda d:(d+8)%16
right=lambda d:(d+4)%16
left=lambda d:(d+12)%16
BELT={'yellow':('transport-belt','underground-belt','splitter',5),'red':('fast-transport-belt','fast-underground-belt','fast-splitter',7),'blue':('express-transport-belt','express-underground-belt','express-splitter',9)}
ELECTRIC={'inserter','mining-drill','assembling-machine','lab','beacon','roboport','electric-turret','rocket-silo','pump','radar','cargo-landing-pad'}
SUPPLY={'small-electric-pole':(2.5,7.5),'medium-electric-pole':(3.5,9),'substation':(9,18),'big-electric-pole':(2,32)}

class World:
    def __init__(w,ground=HERE+'/data/ground.txt',home=True):
        w.occ={}; w.ents=[]; w.wires=[]; w.pointed=set(); w.spans=defaultdict(set); w.fluid={}; w.stage=None; w.stages={}; w.order=[]; w.gone=defaultdict(list); w.reserved=set()
        w.res={}
        if ground:
            g=read_terrain(ground); w.g=g
            w.blocked=set(g.blocking())|{(x+a,y+b) for x,y in g.cliffs for a in(-1,0,1) for b in(-1,0,1)}
            for k,c in g.resources.items():
                for p,a in c.items(): w.res[p]=(k,a)
        else: w.blocked=set()
    def begin(w,name): w.stage=name; w.stages[name]=[]; w.order.append(name)
    def tiles(w,n,x,y,d=0):
        a,b=SIZE[n][:2]
        if d in(E,W): a,b=b,a
        return [(x+i,y+j) for i in range(a) for j in range(b)]
    def free(w,c): return c not in w.occ and c not in w.blocked and c not in w.reserved
    def put(w,n,x,y,d=0,**kw):
        """x,y: the top-left tile."""
        t=w.tiles(n,x,y,d)
        for c in t:
            if c in w.occ or c in w.blocked: raise ValueError(f"{n} at {x},{y}: {c} taken by {w.occ[c]['n'] if c in w.occ else 'ground'} {w.occ[c]['t'] if c in w.occ else ''}")
        a,b=SIZE[n][:2]
        if d in(E,W): a,b=b,a
        e=dict(n=n,x=x+a/2,y=y+b/2,d=d,t=(x,y),**kw); w.ents.append(e); 
        if w.stage: w.stages[w.stage].append(e)
        for c in t: w.occ[c]=e
        dx,dy=V[d]if d in V else(0,0)
        if n.endswith('transport-belt'): w.pointed.add((x+dx,y+dy))
        elif n.endswith('underground-belt') and kw.get('type')=='output': w.pointed.add((x+dx,y+dy))
        elif n.endswith('splitter'):
            for c in t: w.pointed.add((c[0]+dx,c[1]+dy))
        return e
    def take(w,x,y):
        """Drop what stands on a tile from the drawing (a later stage removes it)."""
        e=w.occ[(x,y)]
        for c in [c for c,q in w.occ.items() if q is e]: del w.occ[c]
        w.ents.remove(e); w.gone[w.stage].append(e); dx,dy=V[e['d']]if e['d'] in V else (0,0)
        if 'belt' in e['n']: w.pointed.discard((x+dx,y+dy))
        if e in w.stages.get(w.stage,[]): w.stages[w.stage].remove(e); w.gone[w.stage].remove(e)
        return e
    # ---- belts
    def b(w,x,y,d,n=1,k='yellow'):
        for i in range(n):
            w.put(BELT[k][0],x,y,d); x+=V[d][0]; y+=V[d][1]
        return x,y
    def path(w,pts,k='yellow',last=None):
        """Belt through corner points, straight between them; the last tile faces on (or `last`)."""
        for i,(p,q) in enumerate(zip(pts,pts[1:])):
            d=E if q[0]>p[0] else W if q[0]<p[0] else S if q[1]>p[1] else N
            n=abs(q[0]-p[0])+abs(q[1]-p[1])
            w.b(p[0],p[1],d,n,k)
        w.put(BELT[k][0],pts[-1][0],pts[-1][1],last if last is not None else d)
    def split(w,x,y,d,k='yellow',**kw): return w.put(BELT[k][2],x,y,d,**kw)
    def ug(w,x,y,d,gap,k='yellow'):
        """entrance at x,y; exit gap+1 tiles on"""
        a=V[d]; w.put(BELT[k][1],x,y,d,type='input'); X,Y=x+a[0]*(gap+1),y+a[1]*(gap+1); w.put(BELT[k][1],X,Y,d,type='output')
        for i in range(gap+2): w.spans[(x+a[0]*i,y+a[1]*i)].add((k,d%8))
        return X+a[0],Y+a[1]
    def ins(w,x,y,drop,n='inserter',**kw): return w.put(n,x,y,opp(drop),**kw)
    def route(w,src,sd,dst,dd,k='yellow',avoid=(),box=None,ugc=3,dry=False,lim=400000):
        """A* belt: first tile at src fed by something heading sd, last tile dst facing dd."""
        name,un,_,reach=BELT[k]; avoid=set(avoid)
        ok=lambda c:(c not in w.occ and c not in w.blocked and c not in avoid and c not in w.reserved and (box is None or box[0]<=c[0]<=box[2] and box[1]<=c[1]<=box[3]))
        okp=lambda c:ok(c) and c not in w.pointed
        if not ok(src): raise ValueError(f'route src {src} taken {w.occ.get(src)}')
        if not ok(dst): raise ValueError(f'route dst {dst} taken {w.occ.get(dst)}')
        h=lambda p:abs(p[0]-dst[0])+abs(p[1]-dst[1])
        q=[];best={};prev={}
        s=((src[0]-V[sd][0],src[1]-V[sd][1]),sd,2); best[s]=0; heapq.heappush(q,(h(s[0]),s)); prev[s]=None   # what feeds the first tile
        end=None;it=0
        while q:
            f,s=heapq.heappop(q); it+=1
            if it>lim: break
            p,d,u=s; g=best[s]
            if f-h(p)>g+1e-6: continue
            if p==dst and d==dd: end=s;break
            v=V[d]; c=(p[0]+v[0],p[1]+v[1])
            if (ok(c) if u==2 else okp(c)):
                for d2 in V:
                    if d2==opp(d): continue
                    t=(c,d2,0); ng=g+1+(0 if d2==d else .5)
                    if ng<best.get(t,1e9): best[t]=ng;prev[t]=s;heapq.heappush(q,(ng+h(c),t))
                if (k,d%8) not in w.spans.get(c,()):
                    for j in range(2,reach+1):
                        r=(c[0]+v[0]*j,c[1]+v[1]*j)
                        m=(c[0]+v[0]*(j-1),c[1]+v[1]*(j-1))
                        o=w.occ.get(m)
                        if o and o['n']==un and o['d']%8==d%8: break
                        if okp(r) and (k,d%8) not in w.spans.get(r,()):
                            t=(r,d,1); ng=g+1+j+ugc
                            if ng<best.get(t,1e9): best[t]=ng;prev[t]=s;heapq.heappush(q,(ng+h(r),t))
        if not end: raise ValueError(f'no route {src}->{dst}')
        chain=[];s=end
        while s: chain.append(s); s=prev[s]
        chain.reverse()
        if dry: return best[end]
        cells=[]
        for i,(p,d,u) in enumerate(chain):
            if u==2: continue
            if u: p0=chain[i-1][0]; cells.append((p0[0]+V[d][0],p0[1]+V[d][1]))
            cells.append(p)
        dup=[c for c in cells if cells.count(c)>1]
        if dup: return w.route(src,sd,dst,dd,k,avoid|{dup[0]} if dup[0] not in(src,dst) else avoid|{next(c for c in cells if c not in(src,dst))},box,ugc,dry,lim)
        for i,(p,d,u) in enumerate(chain):
            if u==2: continue
            if u:
                p0,d0,_=chain[i-1]; c=(p0[0]+V[d][0],p0[1]+V[d][1])
                w.ug(c[0],c[1],d,abs(p[0]-c[0])+abs(p[1]-c[1])-1,k)
            else: w.put(name,p[0],p[1],d)
        return best[end]
    # ---- pipes: every pipe cell belongs to a fluid net; cells beside another net's pipes are kept clear
    def fport(w,x,y,net): w.fluid[(x,y)]=net      # the cell just OUTSIDE a machine's fluid box, or a pipe cell
    def pipe(w,pts,net,into=None,box=None,lim=400000,ugc=4):
        """Pipes joining the cells pts[0]->pts[1]...; a cell already of the net is joined to."""
        for a,b_ in zip(pts,pts[1:]): w._pipe(a,b_,net,box,lim,ugc,into)
    def _pipe(w,src,dst,net,box,lim,ugc,into=None):
        def ok(c):
            if c in w.blocked or c in w.reserved: return False
            if box and not(box[0]<=c[0]<=box[2] and box[1]<=c[1]<=box[3]): return False
            o=w.occ.get(c)
            if o: return w.fluid.get(c)==net and o['n']=='pipe'
            if w.fluid.get(c,net)!=net: return False
            for v in V.values():
                m=(c[0]+v[0],c[1]+v[1]); f=w.fluid.get(m)
                if f and f!=net and (w.strict or m in w.occ and w.occ[m]['n']=='pipe') and not (m in w.occ and w.occ[m]['n']!='pipe'): return False
                if (m,opp_v(v)) in w.uopen and w.uopen[(m,opp_v(v))]!=net: return False
            return True
        h=lambda p:abs(p[0]-dst[0])+abs(p[1]-dst[1])
        if not ok(src): raise ValueError(f'pipe src {src} taken {w.occ.get(src)} {w.fluid.get(src)}')
        if not ok(dst): raise ValueError(f'pipe dst {dst} taken {w.occ.get(dst)} {w.fluid.get(dst)}')
        s0=(src,None); best={s0:0};prev={s0:None};q=[(h(src),0,s0)];end=None;it=0;cnt=1
        while q:
            f,_,s=heapq.heappop(q);it+=1
            if it>lim: break
            p,ud=s;g=best[s]
            if f-h(p)>g+1e-6: continue
            if p==dst: 
                if ud is None or ud==into: end=s;break
            for d,v in V.items():
                c=(p[0]+v[0],p[1]+v[1])
                # a pipe-to-ground exit leads on only straight ahead
                if ud is not None and d!=ud: continue
                if ok(c):
                    t=(c,None);ng=g+(0.2 if c in w.occ else 1)
                    if ng<best.get(t,1e9): best[t]=ng;prev[t]=s;cnt+=1;heapq.heappush(q,(ng+h(c),cnt,t))
                    if ('p',d%8) in w.spans.get(c,()) or c in w.occ: continue
                    for j in range(2,11):
                        r=(c[0]+v[0]*j,c[1]+v[1]*j); m=(c[0]+v[0]*(j-1),c[1]+v[1]*(j-1)); o=w.occ.get(m)
                        if o and o['n']=='pipe-to-ground' and o['d']%8==d%8: break
                        if ok(r) and r not in w.occ and ('p',d%8) not in w.spans.get(r,()):
                            t=(r,d);ng=g+ugc+j*.3+1
                            if ng<best.get(t,1e9): best[t]=ng;prev[t]=s;cnt+=1;heapq.heappush(q,(ng+h(r),cnt,t))
        if not end: raise ValueError(f'no pipe {net} {src}->{dst}')
        ch=[];s=end
        while s: ch.append(s);s=prev[s]
        ch.reverse()
        cells=[]
        for i,(p,ud) in enumerate(ch):
            if ud is not None: cells.append((ch[i-1][0][0]+V[ud][0],ch[i-1][0][1]+V[ud][1]))
            cells.append(p)
        dup=[c for c in cells if cells.count(c)>1]
        if dup:
            new=[c for c in set(dup) if c not in w.reserved and c not in(src,dst)] or [next(c for c in cells if c not in(src,dst) and c not in w.reserved)]; w.reserved|=set(new)
            try: return w._pipe(src,dst,net,box,lim,ugc,into)
            finally: w.reserved-=set(new)
        for i,(p,ud) in enumerate(ch):
            if ud is None:
                if p not in w.occ: w.put('pipe',*p); w.fluid[p]=net
            else:
                p0=ch[i-1][0];v=V[ud];c=(p0[0]+v[0],p0[1]+v[1])
                w.put('pipe-to-ground',c[0],c[1],opp(ud)); w.put('pipe-to-ground',p[0],p[1],ud)   # faces its open end
                w.fluid[c]=w.fluid[p]=net; w.uopen[(c,(-v[0],-v[1]))]=net; w.uopen[(p,v)]=net
                for j in range(abs(p[0]-c[0])+abs(p[1]-c[1])+1): w.spans[(c[0]+v[0]*j,c[1]+v[1]*j)].add(('p',ud%8))
    uopen={}; strict=False      # strict: keep clear of another net's ports before their pipes are laid, too
    def pug(w,x0,y0,x1,y1,net):
        '''one pair of underground pipes, straight, open at both far ends'''
        d=E if x1>x0 else W if x1<x0 else S if y1>y0 else N; v=V[d]
        w.put('pipe-to-ground',x0,y0,opp(d)); w.put('pipe-to-ground',x1,y1,d); w.fluid[(x0,y0)]=w.fluid[(x1,y1)]=net; w.uopen[((x0,y0),(-v[0],-v[1]))]=net; w.uopen[((x1,y1),v)]=net
        for j in range(abs(x1-x0)+abs(y1-y0)+1): w.spans[(x0+v[0]*j,y0+v[1]*j)].add(('p',d%8))
    # ---- poles
    def poles(w,pole='medium-electric-pole',targets=None,box=None,avoid=()):
        """Greedy: poles so that every electric thing of this stage is supplied, all joined to the poles that stand."""
        sup,reach=SUPPLY[pole]; P=[(e['x'],e['y'],e['n']) for e in w.ents if e['n'] in SUPPLY and not e.get('isle')]
        cons=targets if targets is not None else [e for e in w.stages[w.stage] if SIZE[e['n']][2] in ELECTRIC or e['n'] in('steam-engine','steam-turbine','solar-panel')]
        def hit(px,py,s,e):
            a,b=SIZE[e['n']][:2]
            if e['d'] in(E,W): a,b=b,a
            return abs(px-e['x'])<s+a/2-1e-6 and abs(py-e['y'])<s+b/2-1e-6
        todo=[e for e in cons if not any(hit(x,y,SUPPLY[n][0],e) for x,y,n in P)]
        cov=defaultdict(set); av=set(avoid)
        def cand(e):
            a,b=SIZE[e['n']][:2]
            if e['d'] in(E,W): a,b=b,a
            r=int(sup+max(a,b)/2)+1; X,Y=int(e['x']),int(e['y'])
            for x in range(X-r,X+r+1):
                for y in range(Y-r,Y+r+1):
                    if hit(x+.5,y+.5,sup,e) and w.free((x,y)) and (x,y) not in av and (x,y) not in w.fluid and (x,y) not in w.pointed: yield (x,y)
        for i,e in enumerate(todo):
            for c in cand(e): cov[c].add(i)
        left_=set(range(len(todo))); made=[]
        near=lambda c:min(((c[0]+.5-x)**2+(c[1]+.5-y)**2)**.5-min(reach,SUPPLY[n][1]) for x,y,n in P) if P else 0
        while left_:
            best=None
            for c,s in cov.items():
                k=len(s&left_)
                if not k: continue
                nr=near(c); sc=(nr<=0, k if nr<=0 else -nr, -abs(nr))
                if best is None or sc>best[0]: best=(sc,c)
            if best is None:
                print('  NO POLE for',[(todo[i]['n'],todo[i]['t']) for i in left_][:12],len(left_)); break
            c=best[1]
            if near(c)>0 and P: made+=w.chain(c,pole)
            if w.free(c): w.put(pole,*c); made.append(c)
            P=[(e['x'],e['y'],e['n']) for e in w.ents if e['n'] in SUPPLY and not e.get('isle')]
            left_-={i for i in left_ if any(hit(x,y,SUPPLY[n][0],todo[i]) for x,y,n in P[-(len(made)):])}
        return made
    def chain(w,c,pole='medium-electric-pole'):
        """Poles from the nearest standing one towards c, until c is in reach."""
        reach=SUPPLY[pole][1]; made=[]
        a0,b0=SIZE[pole][:2]; off=a0/2
        for _ in range(200):
            P=[(e['x'],e['y'],e['n']) for e in w.ents if e['n'] in SUPPLY and not e.get('isle')]
            t=(c[0]+off,c[1]+off); D=lambda p,q:((p[0]-q[0])**2+(p[1]-q[1])**2)**.5
            x,y,n=min(P,key=lambda p:D(p,t)-min(reach,SUPPLY[p[2]][1])); R=min(reach,SUPPLY[n][1])
            if D((x,y),t)<=R: return made
            best=None; r=int(R)
            for i in range(int(x)-r,int(x)+r+1):
                for j in range(int(y)-r,int(y)+r+1):
                    q=(i+off,j+off)
                    if D(q,(x,y))<=R and all(w.free(z) and z not in w.fluid and z not in w.pointed for z in w.tiles(pole,i,j)):
                        s=D(q,t)
                        if best is None or s<best[0]: best=(s,i,j)
            if best is None or best[0]>=D((x,y),t)-.1: raise ValueError(f'pole chain stuck at {x,y} to {c}')
            w.put(pole,best[1],best[2]); made.append(best[1:])
        return made
def opp_v(v): return (-v[0],-v[1])
def raw(item,n=1,out=None,stop=()):
    """the plain ingredients of a crafting tree, down to what no hand recipe makes"""
    out=out if out is not None else defaultdict(float); r=REC.get(item)
    if item in stop or not r: out[item]+=n; return out
    y=sum(o[1] for o in r['o'] if o[0]==item)
    for i,k,_ in r['i']: raw(i,k*n/y,out,stop)
    return out
def box(x0,y0,x1,y1): return {(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)}
