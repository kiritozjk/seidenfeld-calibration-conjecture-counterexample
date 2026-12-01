"""Exact reproduction of the 1985 one-note conjecture counterexample.
Python 3 standard library only. No simulation or floating point.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

def constant(h):
    return F(1,2)

def switched(h):
    if len(h)>=3:
        if h[:3]==(0,0,0): return F(1,5)
        if h[:3]==(1,1,1): return F(4,5)
    return F(1,2)

def posterior(h):
    return F(1+sum(h),2+len(h))

def evaluate(n, policy):
    cal=bs=mass=F(0)
    for x in product((0,1),repeat=n):
        w=F(1,(n+1)*comb(n,sum(x)))
        groups={}
        for i,y in enumerate(x):
            p=policy(x[:i])
            assert 0<=p<=1
            groups.setdefault(p,[]).append(y)
            bs+=w*(p-y)**2/n
        cal+=w*sum(len(ys)*(p-F(sum(ys),len(ys)))**2
                   for p,ys in groups.items())/n
        mass+=w
    assert mass==1
    return cal,bs

def main():
    print("N | Constant REL | Switched REL | Gain | Honest REL")
    total=0
    for n in range(1,13):
        a,b,c=(evaluate(n,p) for p in (constant,switched,posterior))
        total+=2**n
        assert a[0]==F(n+2,12*n)
        assert a[1]==F(1,4)
        if n>=4:
            gain=F(9*n*n-47*n+20,200*n*n)
            assert a[0]-b[0]==gain
            assert a[1]-b[1]==F(9*(n-3),200*n)
        else:
            assert a==b
        if n>=5:
            assert b[0]<a[0]
        if n==5:
            assert a==(F(7,60),F(1,4))
            assert b==(F(43,375),F(29,125))
            assert c==(F(7,40),F(43,200))
            assert 2*(a[0]-b[0])==F(1,250)
        print(n,a[0],b[0],a[0]-b[0],c[0],sep=" | ")
    print("PASS",total,"distinct horizon-path pairs, three policies each")

if __name__=="__main__":
    main()
