"""ICET draft 1.1, folio 64. Numerical illustration only / 数值示例，不含脑数据。
Run with Python 3.9+ in this directory. No external packages required.
"""
from fractions import Fraction as F
from itertools import product
import csv
from pathlib import Path
def trial(g,u,v):
    x=y=F(0)
    states=[]
    assert len(u)==len(v)
    for a,b in zip(u,v):
        x,y=F(3,5)*x+a+g*(y-x), F(3,5)*y+b+g*(x-y)
        states.append((x,y))
    return states
def main():
    for stream in product([-1,0,1], repeat=6):
        a=trial(F(0),stream,stream)
        b=trial(F(1,5),stream,stream)
        assert a==b and all(x==y for x,y in a)
    print('Matched 6-step input sequences / 同驱动序列',3**6)
    for g in [F(0),F(1,5)]:
        a=trial(g,[1,0],[0,0])
        assert a==[(1,0),(F(3,5)-g,g)]
        assert trial(g,[0,0],[1,0])==[(y,x) for x,y in a]
        print('g =',float(g),' states',[(float(x),float(y)) for x,y in a])
    with Path(__file__).with_name('proxy_scores.csv').open(encoding='utf-8-sig') as f:
        rows={r['dataset']:r for r in csv.DictReader(f)}
    for name in ('umn','drew','rohe','audio','erp'):
        row=rows[name]
        gain=float(row['brier_N'])-float(row['brier_full'])
        assert abs(gain-float(row['gain']))<1e-10
        assert gain<0 and float(row['q005'])<0<float(row['q995'])<0.001
        print(f"{name:6s}  gain {gain:+.6f}  99% [{float(row['q005']):+.6f}, {float(row['q995']):+.6f}]")
    print('PASS. No inference about experience or identity. / 通过。不能判定体验或身份。')
if __name__=='__main__':
    main()
