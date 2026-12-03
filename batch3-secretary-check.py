from fractions import Fraction
from math import floor, sqrt


def gain(r,v):
    m=floor(2*(r+1)*v)
    return (v*m*(m-1)/2 - (m*m-1)*m / (6*(r+1))) / (r*r)


if __name__ == "__main__":
    for r in range(1,20):
        for v in (Fraction(i,40) for i in range(1,21)):
            positive = sum(max(0,v-Fraction(i+j,2*r+2)) for i in range(1,r+1) for j in range(1,r+1))
            m = floor(2*(r+1)*v)
            assert positive == v*m*(m-1)/2 - Fraction(m*(m*m-1),6*(r+1))
    for n in (100,10000,1000000):
        v=0.5
        for r in range(n-1,0,-1):
            v-=gain(r,v)
        print(n, (n+1)*v/sqrt(n))
