"""Finite arithmetic bounds from Sections 3-6. Python 3 with python-flint."""
from fractions import Fraction as Q
from flint import arb as R,ctx
ctx.prec=192

L=4096
d=Q(1,50)
ratio=10**8
eps=Q(1,10**90)
# Verify strict Peierls bound and strict subcritical residue criterion.
x=Q(8,25)
circuit=1/(1-x)**2-(1+2*x+3*x**2)
assert circuit<1-Q(1,25)
assert 26**27*eps<1
print("star circuit sum",float(circuit))
# diameter in maximum norm d times the larger radius implies at least 200 cells.
assert d*ratio>2*L*200
cells=(2*ratio+3)**3
# any path of 200 cells has one residue class containing at least eight.
assert (200+26)//27==8
small=cells*26**199*eps**8
# large-only crossing requires 2000 jumps
assert L-4>2000*2*(1+d)
adj=Q(8,10)*(1+d)**3
big=(2*(L+2))**3*adj**2000
assert small+big<eps and small<Q(4,10**414) and big<Q(4,10**131)
def dec(q):return R(q.numerator)/R(q.denominator)
print('diameter, large chain',dec(small),dec(big))
print('worst neighbor excess model',dec(adj))
V=4*R.pi()/3
diam=(1+2/R(3).sqrt())*R('.75')
volume=R(3).sqrt()/2*R('.75')**2*R('1.15')
occ=1-(-R('.1')*R('3.799')**3*volume/V).exp()
assert diam**2+R('1.15')**2<4 and occ>R('.5196')
print('triangular prism occupied',occ)
def row(n):
    lower=n*R('.1')*R('.999')**3
    upper=R('.1')*(R('3.8')**3+(n-1)*(1+R('2.8')/ratio)**3)
    print(n, 'fraction bracket', (-upper).exp(),(-lower).exp())
    return (-upper).exp(),(-lower).exp()
table=[(1,'.00413','.906'),(4,'.00306','.672'),(6,'.00251','.550'),
       (64,'.00000760','.00170'),(128,'.0000000126','.00000287')]
for n,low,high in table:
    a,bound=row(n)
    assert R(low)<a<bound<R(high)
assert R('.3')*R('.999')**2*ratio>1
assert (-R('6.4')).exp()>R('.0016')
k=R('.5')
la=4/V
b=500*4/(V*k**3)
a0=k*b.root(3)/((1-k)*la.root(3)+k*b.root(3))
C=la*V/4*a0**3
alternative=V/4*(la*a0**4+b*k**3/(1-k)**3*(1-a0)**4)
assert alternative.overlaps(C) and 0<C<1 and k<a0<1
print("optimal cone height, exponent",a0,C)
mean_upper=(-2000*(1-(-R(1)).exp())/280).exp()
assert mean_upper<R('.011') and (-R(1)).exp()>R('.367')
r=R('.75')
y=500/(1+k)**3*(1-r)**4
upper=(-r**4*81).exp()+(-y*81).exp()
assert y>R('.57') and upper<R('8e-12')
assert r**4*(1-(-R('.47')).exp())>R('.1')
print("mean substitution, eligible exponent, late residual",mean_upper,y,upper)
print("PASS")
