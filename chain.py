import sys
T={}
for l in open('challenge/techs.txt'):
    p=[x.strip() for x in l.split(' | ')]
    if len(p)<4: p+=['']*(4-len(p))
    T[p[0]]=(p[1].split(),p[2],p[3])
def clo(n,s):
    if n in s: return
    for q in T[n][0]: clo(q,s)
    s[n]=1
known=set('worker-robots-speed-1 worker-robots-storage-1 steam-power electronics planet-discovery-fulgora'.split())
for goal in sys.argv[1:]:
    s={k:1 for k in known}; clo(goal,s)
    print('==',goal); tot={}
    for n in s:
        if n in known: continue
        c=T[n][1]; print('  ',n,'|',c,'|',T[n][2][:90])
        if 'x' in c and not c.startswith('{'):
            k=int(c.split('x')[0]); t=float(c.split('x')[1].split()[0]); tot['sec']=tot.get('sec',0)+k*t
            for i in c.split()[1:]: tot[i]=tot.get(i,0)+k
    print(tot)
