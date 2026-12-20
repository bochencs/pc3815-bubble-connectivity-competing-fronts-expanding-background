"""Order statistic intervals over four independent sizes with sample pairing across histories."""
from math import comb,exp
from fractions import Fraction
import csv, statistics, re
from pathlib import Path
n=256
# simultaneous 95% or higher coverage for 4*3*2 medians
def tail(k):return Fraction(2*sum(comb(n,j) for j in range(k)),2**n)
k=max(j for j in range(n//2+1) if 24*tail(j)<=Fraction(1,20))
print('order statistics',k,n+1-k,'Bonferroni simultaneous coverage at least',float(1-24*tail(k)))
def band(vals):
    y=sorted(vals)
    assert len(y)==n
    return f'{statistics.median(y):.6f} [{y[k-1]:.6f},{y[n-k]:.6f}]'
def meanI(u,d):
    first,second=0.,0.
    for factor,start,end in [(.18,.02,.10),(20.,.76+d,.84+d)]:
        x=min(max(0,u-start),end-start)
        first+=factor*x/(end-start)*sum([(u-start)**3,-1.5*(u-start)**2*x,(u-start)*x**2,-.25*x**3])
    return first
table=[line.split('|')[1:-1] for line in Path('NUMERICS.md').read_text().splitlines()
       if re.match(r'^\| [0-9]+ ',line)]
assert len(table)==12 and k==103 and 1-24*tail(k)>Fraction(9666,10000)
def verify_column(label,arr):
    middle,low,high=map(float,re.findall(r'[.0-9]+',label))
    v=sorted(arr)
    assert abs(middle-statistics.median(v))<.00005
    assert low<=v[k-1]<low+.0001 and high-.0001<v[n-k]<=high
for L in [8,12,16,24]:
    rows=list(csv.DictReader(open(f'winding-{L}.csv')))
    assert len(rows)==3*n
    for j in range(n):
        xyz=rows[3*j:3*j+3]
        assert all(int(a['trial'])==j and int(a['side'])==L for a in xyz)
        assert len({(a['n1'],a['n2']) for a in xyz})==1
        assert [float(a['pause']) for a in xyz]==[0,.22,.65]
        for a,b in zip(xyz,xyz[1:]):
            if float(a['first'])<0:continue
            assert float(b['first'])<0 or float(a['first'])-1e-9<=float(b['first'])<=float(a['first'])+float(b['pause'])-float(a['pause'])+1e-9
    for j,d in enumerate([0.,.22,.65]):
        r=rows[j::3]
        u=[float(a['first']) for a in r]
        f=[float(a['void']) for a in r]
        for x,y in zip(u,f):
            if x<0:assert y==-1
            else:assert abs(exp(-meanI(x,d))-y)<1e-9
        assert min(u)>0 and max(u)<1.105+d and min(f)>0
        if L==24:
            t=statistics.median(u)
            part=20*(max(0,t-.76-d)**4-max(0,t-.84-d)**4)/.32
            assert round(100*part/meanI(t,d))==[58,31,0][j]
        side,delay,timeband,voidband=table.pop(0)
        assert float(side)==L and float(delay)==d
        verify_column(timeband,u)
        verify_column(voidband,f)
        print(L,d,'nonwrapped',u.count(-1),'u',band([x if x>0 else float('inf') for x in u]),'Pf',band(f))
assert not table
print("Checked all 24 medians and 48 outward endpoints.")
