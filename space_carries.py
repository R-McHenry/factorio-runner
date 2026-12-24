"""Two orders for one chest, one straight after the other: the game keeps only the first. This puts `at +2m` between such lines of a plan."""
import re,sys
for p in sys.argv[1:]:
    out=[];last=None
    for l in open(p).read().split('\n'):
        m=re.search(r'carry .* in @(-?\d+,-?\d+)',l)
        if m:
            if last==m[1]: out.append('  at +2m')
            last=m[1]
        elif l.strip() and not l.strip().startswith('#') and not l.strip().startswith('['): last=last if 'at +2m' in l and False else (last if l.strip().startswith('when') else None)
        out.append(l)
    open(p,'w').write('\n'.join(out))
