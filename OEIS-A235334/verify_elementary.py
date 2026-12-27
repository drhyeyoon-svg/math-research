"""A235334-elementary-review-en / selected exact algebra checks. Requires Python 3 + SymPy.
No search over candidates n. This is not a formal proof checker.
"""
from itertools import product, combinations
from math import prod
import sympy as s
if not __debug__:
    raise RuntimeError("Assertions must be enabled. Run without -O.")
F = s.Rational
def eq(x, y=0):
    assert s.cancel(x-y) == 0, s.factor(x-y)

def positive_after(f, x, lo):
    # All coefficients of the shifted numerator must be nonnegative.
    g = s.cancel(f.subs(x, x+lo))
    for part in s.fraction(g):
        poly = s.Poly(part, x)
        assert poly.nth(0) > 0 and all(a >= 0 for a in poly.all_coeffs()), poly

a,b,c,d,p,q,h,l,m,n,x,y,z,u,v = s.symbols("a b c d p q h l m n x y z u v")
signs=(-1,1)
for C,delta in product(signs, repeat=2):
    G=a*b*l+2*C
    eq((b+G*a*l)*(l+G*a*b)-(G+delta)**2*(b*l+G*a),
       -G*(a*(b*b-1)*(l*l-1)+2*(C+delta)*(G*a+b*l)))
assert {x*x%9 for x in range(9) if x*x%3 == 1} == {1,4,7}
assert {x for x in range(9) if x*x%9 == 1} == {1,8}
assert 3 not in {x*x%7 for x in range(7)}
assert {x*x%13 for x in range(13)}.isdisjoint({6,7})
assert [x for x in range(4,19) if s.isprime(x) and x%3==1] == [7,13]
assert F("4.04")**2 < 57*F(".96")**2
assert F(3,17*57) < F(".01") and F(2,17*57)+F(1,17**2) < F(".01")
assert F(".99")+F(".99")**2 > F("1.96")
blocks=(a,b,c,d)
n=prod(blocks)
Q2=(a*b+c*d)*(a*c+b*d)*(a*d+b*c)
eq(Q2/n**2, sum(1/t**2+t**2/n for t in blocks))
for sg in product(signs,repeat=4):
    if prod(sg)!=-1: continue
    R=n*sum(k/t for k,t in zip(sg,blocks))
    S=sum(k*t for k,t in zip(sg,blocks))
    eq(Q2,R**2+n*S**2)
    for xx in product(signs,repeat=4):
        if prod(xx)!=-1: continue
        r=sum(k*t for k,t in zip(sg,xx))
        assert r in (-4,0,4) and r%4==0
        assert all(j%9 in (0,1,8) for j in range(9)
                   if (4*j-r*xx[0])%9==0)
eq(Q2.subs(d,a+b+c), ((a+b)*(b+c)*(a+c))**2)
r=((u-1)*s.Symbol('w')-(u+1)*v)/2
w=s.Symbol('w')
eq((w+r)*(u-1),(v+r)*(u+1))
print('PASS 1-5: four blocks, 8 sign choices, degeneracy')
# Case 3 | n in Section 6. Here p=3, q>=19.
assert 1+F(2,3*19**2-2)<F("1.002")
assert F("1.002")*(1+F(31,19**2)) < F("1.10")**2
assert F("1.10")+F(10,19)<2-F(2,19)
# Cases with p>=17
E=F('1.001')
assert 1+F(2,17*19**2-2)<E
positive_after(p*(p+2)**2-2-2*p**2,p,17)
positive_after(4-(1+1/p**2)*(1+(3*p**2+4)/(p+2)**2),p,17)
positive_after(F('1.02')**2-E*(1+(3*p**2+4)/(16*p-1)**2),p,17)
positive_after(F('.20')-(1+3*p)/(16*p-1),p,17)
def size2(nums, den):
    return sum(1/t**2+t**2/den for t in nums)
M=p*q*v
G=u*w
eq(q**2*size2((p*q,v,u,w),M*G),(1+M/G)*(1/p**2+q**2/v**2)+(1+G/M)*(q**2/u**2+q**2/w**2))
M=p*u*v
G=q*w
X,Y,T=q/u,q/v,M/G
eq(q**2*size2((p*q,u,v,w),M*G),
   1/p**2+T*X**2*Y**2+T**2*X**2*Y**2/p**2+1/T+(1+T/p**2)*(X**2+Y**2))
assert 2+(1+E)*(1+E**2)<7 and 4*F('.9')*5>7
positive_after((1+2/p**2)**2-(1+1/p**2)*(1+(1+1/p**2)/p**2),p,17)
assert F(5,17)+1+E<3
positive_after(F('1.18')**2-E*(1+(3*p**2+4)/(3*(p-1))**2),p,17)
positive_after(10*(p*(p+2)-(2*p+1))-2*(2*p+1)**2-2,p,17)
positive_after(p*(p+2)*(p-1)-3*p*(5*p+1)-2,p,17)
positive_after(16*p*(p+2)-3*p*(5*p+1)-2,p,17)
assert F('.004')**2+2*F('.063')**2<F('.008')
assert (F('1.97')-1/F('1.32')-F('.13'))**2>F('2.001')*(1/F('1.32')**2+F('.008'))
assert F('1.413')**2 < 1+1/E and F('2.001')*F('1.008') < F('1.421')**2
assert F('1.32')*F('1.421')<2 and F('1.99')/F('1.32')>F('1.50')
print('PASS 6-8: p=3, both layouts, selected bounds for real p >= 17')
assert (1+F(9,7))*(F(1,9)+F(3,17**2)) < F(".6")**2
assert F(".6")*3+1<3
assert (3+1+1)%3 != 1
assert 2+F(10,9)<4
eq((a*d+b*c).subs(d,a+b+c),(a+b)*(a+c))
eq((b*c-a*d).subs(d,a+b+c),(b-a)*(c-a)-2*a**2)
eq((2*(b*c-a*d)).subs(d,a+b+c).subs(c,(a*b-a-b-1)/2).subs(b,a+h),
   (h-4)*a*(a+h)-h*(h+1))
# Each unordered edge has two signs. Exhaust the abstract 2^12 assignments.
edges=list(combinations(range(4),2))
kept=0
for sgn in product(signs, repeat=12):
    incident=[1]*4
    for i,(j,k) in enumerate(edges):
        incident[j]*=sgn[2*i]
        incident[k]*=sgn[2*i+1]
    if prod(incident)==-1:
        kept+=1
        assert sum(sgn[2*i]==sgn[2*i+1] for i in range(6)) in (1,3,5)
assert kept==2048
# For fixed u, each remaining X_j occurs twice, each pair sum once.
for U in blocks:
    denom=1
    roots=[]
    squares=[]
    for V in blocks:
        if U==V: continue
        R,S=[i for i in blocks if i not in (U,V)]
        denom*=R*S
        squares.append(U*V+R*S)
        roots.extend([R,S])
    eq(denom,(n/U)**2)
    eq(prod(squares),Q2)
    assert all(roots.count(V)==2 for V in blocks if V!=U)
assert F(8,17**2)+F(2,17**4)<F('.03') and F(2,17)+F(1,17**2)<F('.13')
assert F('2.42')**2*(1+F(2,17**2))<6
assert F('2.42')+3+F(4,17)+F(1,17**2)<6
positive_after((4*x-F('1.13'))**2-F('1.03')-8*x-6,x,2)
assert F('4.87')**2-F('1.03')>14
assert F('2.87')**2-F('1.03')>F('7.2') and F('3.13')**2-1<9
assert (2-F(1,17))**2>3 and F(49,8)>6+F(1,17)
positive_after(2*a**2-2-30*a,a,17)
# Independent exact finishing identity for K=sigma_1=sigma_cd=1.
g=a*b
for A in signs:
    D=A*(b-a)
    H=8*g+(D-1)**2
    qexpr=z*(3*g-D)-g
    rhs=(g+z)*(g*z**2+(a**2+b**2)*z+g)
    eq((qexpr**2-rhs).subs(z,H),-g*H**2*(D+2)**2)
print('PASS 9-11: parity, bounds, and alternative last identity')
# Appendix A. Cross multiplication, differences and determinant sign conventions.
U=s.symbols('U0:4')
V=s.symbols('V0:4')
W=s.symbols('W0:4')
def D(i,j):
    return U[i]*V[j]-V[i]*U[j]
eq((V[2]-V[0])*(U[0]+U[1])-(U[2]-U[0])*(V[0]+V[1]),D(0,2)+D(1,2)+D(0,1))
eq((V[3]-V[1])*(U[2]+U[3])-(U[3]-U[1])*(V[2]+V[3]),D(1,3)+D(1,2)+D(2,3))
eq((1+x*a)*(1+y*b)-(1+x*b)*(1+y*a),(y-x)*(b-a))
eq(y/(1+y*a)-x/(1+x*a),(y-x)/((1+y*a)*(1+x*a)))
eq((V[0]*W[1]+V[1]*W[0])/(U[0]*V[1]+U[1]*V[0]),
   (W[0]/V[0]+W[1]/V[1])/(U[0]/V[0]+U[1]/V[1]))
eq(1-((1+x*w)*(1+y*u))/((1+x*u)*(1+y*w)),(y-x)*(w-u)/((1+x*u)*(1+y*w)))
A,B=s.symbols('alpha beta')
one=s.ones(1,3)
P=s.Matrix([list(U[:3])])
C=s.Matrix([list(V[:3])])
det=s.Matrix.vstack(one,P,C).det()
eq(s.Matrix.vstack(one+A*P,one,one-B*C).det(),A*B*det)
eq(det,(U[1]-U[0])*(V[2]-V[1])-(U[2]-U[1])*(V[1]-V[0]))
assert F(1,4)**2 * F(1,2)**3 == F(1,128)
# Twice the exponents in the two layouts. Index 0 denotes the unit.
def exponents(row, col):
    powers=[0]*7
    for seq in [row, col]:
        for power,indices in zip((3,7,11),seq):
            for idx in indices:
                powers[idx]+=power
    return tuple(powers[1:])
assert exponents([(1,),(3,),(5,)],[(2,),(4,),(6,)])==(3,3,7,7,11,11)
assert exponents([(1,),(2,),(1,2)],[(3,),(4,),(5,)])==(14,18,3,7,11,0)
first=(3,3,7,7,11,11)
second=(14,18,3,7,11,0)
assert [5*i+6*j-88 for i,j in zip(first,second)]==[11,35,-35,-11,33,-33]
print('PASS A: divided differences, determinant algebra, constant and exponent vector')
print('Only selected identities, signs and bounds were checked. No formal verification.')
