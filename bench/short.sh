# works.py's lines cut down to what matters for the hull; the losses as counts by kind
python -c "
import sys, re, collections
for l in sys.stdin:
    l = l.rstrip()
    if l.startswith('lost:'):
        c = collections.Counter(w.split('@')[0] for w in l[5:].split()); print('   lost', dict(c)) if c else None; continue
    if l.startswith('wires') and not l.endswith(': 0'): print('   ', l)
    if l.startswith(('hurt', 'wires', 'Trace')): continue
    m = re.match(r'(.*?) hub \d+ tiles (\d+) ghosts (\d+) dry (.*?) free (\d+) \| rnd:(\d+)\((.*?)\) rkt:(\d+)\((.*?)\) mag:(\d+)\((.*?)\) Fe:(\d+).*? C:(\d+)\((.*?)\) S:(\d+)\((.*?)\).*exp:\d+\((.*?)\).*\| (.*)', l)
    print(' '.join([m[1], 'tiles', m[2], 'gh', m[3], 'dry', m[4], '| rnd', m[6], m[7], 'rkt', m[8], m[9], 'mag', m[10], m[11], '| Fe', m[12], 'C', m[13], m[14], 'S', m[15], m[16], 'exp', m[17], '|', m[18]]) if m else l[:150])
"
