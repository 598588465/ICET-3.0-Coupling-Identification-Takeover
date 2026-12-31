"""Two-task report bounds. The example probabilities and stress tests are synthetic."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog


def det(a,b):
    return (a[1]-a[0])*(b[2]-b[0])-(b[1]-b[0])*(a[2]-a[0])


def spread(a):
    return max(a)-min(a)


def box(intervals):
    """Six simultaneous intervals, A0 At A1 B0 Bt B1. Zero = uninformative."""
    if len(intervals)!=6 or not all(0<=l<=u<=1 for l,u in intervals):
        raise ValueError('expected six ordered probability intervals')
    rows=list(product(*intervals))
    values=[det(x[:3],x[3:]) for x in rows]
    scale=min(max(spread(x[:3]) for x in rows),max(spread(x[3:]) for x in rows))
    dist=max(0,min(values),-max(values))
    return dist/(4*scale) if scale else 0


def optimum(a,b):
    """Exact compatibility problem for fixed probabilities, solved numerically.
    alpha=1/lambda, beta=-f/lambda. Variables (alphaA,betaA,alphaB,betaB,xi).
    Eliminate F by imposing |T_A - T_B| <= 2 xi.
    """
    if not len(a)==len(b)>0 or not all(0<=v<=1 for v in (*a,*b)):
        raise ValueError('unmatched or invalid probabilities')
    lhs,rhs=[],[]
    for offset,values in ((0,a),(2,b)):
        for x,y,limit in [(-1,-1,-1)]+[(z,1,1) for z in values]+[(-z,-1,0) for z in values]:
            row=[0]*5
            row[offset:offset+2]=[x,y]
            lhs.append(row)
            rhs.append(limit)
    for p,q in zip(a,b):
        for s in (-1,1):
            lhs.append([s*p,s,-s*q,-s,-2])
            rhs.append(0)
    res=linprog([0,0,0,0,1],A_ub=lhs,b_ub=rhs,bounds=[(1,None),(None,0)]*2+[(0,.5)],method='highs')
    if not res.success: raise ArithmeticError(res.message)
    assert np.max(np.asarray(lhs,dtype=float)@res.x-rhs)<1e-7
    return res.fun


def verify():
    assert __debug__
    a=[F(20,100),F(50,100),F(80,100)]
    b=[F(30,100),F(65,100),F(70,100)]
    pred=b[0]+(b[2]-b[0])*(a[1]-a[0])/(a[2]-a[0])
    L=det(a,b)
    xi=box([(p,p) for p in a+b])
    tb=[(v-F(29,120))/F(2,3) for v in b]
    center=[(x+y)/2 for x,y in zip(a,tb)]
    assert pred==F(1,2) and L==-F(9,100) and xi==F(9,160)
    assert F(29,120)+F(2,3)<=1 and min(tb)>=0 and max(tb)<=1
    assert all(abs(x-y)/2==xi for x,y in zip(a,tb))
    assert abs(optimum(a,b)-float(xi))<1e-10
    assert box([(0,1)]*6)==0 and box([(0,0)]*6)==0
    assert det(a,a[::-1])==0 and abs(optimum(a,a[::-1])-.3)<1e-10
    rng=np.random.default_rng(13518)
    n=100000
    t=rng.random((2,3,n))
    v=np.sort(rng.random((2,2,n)),axis=1)
    p=v[:,0:1,:]+(v[:,1:2,:]-v[:,0:1,:])*t
    d=np.abs(det(*p))
    m=np.min(np.ptp(p,axis=1),axis=0)
    exact=np.max(np.abs(t[0]-t[1]),axis=0)/2
    assert (d<=4*exact*m+1e-14).all()
    for i in range(100):
        x,y=p[:,:,i]
        best=optimum(x,y)
        assert d[i]/(4*m[i])-1e-7<=best<=exact[i]+1e-7
        widths=rng.random(6)*.03
        rect=[(max(0,k-h),min(1,k+h)) for k,h in zip([*x,*y],widths)]
        assert box(rect)<=best+1e-7
    return dict(synthetic_only=True,order=['0','t','1'],A=list(map(float,a)),B=list(map(float,b)),
                prediction_Bt=float(pred),L=float(L),min_xi=float(xi),TB=list(map(float,tb)),
                common_midpoint=list(map(float,center)),reverse_order_min_xi=.3,
                random_bound_checks=n,random_LP_and_box_checks=100,seed=13518)


if __name__=='__main__':
    print(json.dumps(verify(),indent=2))
