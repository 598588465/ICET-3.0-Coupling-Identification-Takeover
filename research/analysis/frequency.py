"""Post hoc sensitivity to a single Fourier bin. No attribution of source."""
import argparse
import json
from pathlib import Path
import numpy as np
from get_eeg import ARMS, PREFIX, starts, inventory, read

FREQ = [0,46,48,50,52,54]


def rates(z):
    u=z-z.mean(axis=0)
    # Direct finite differences on common starts, versus four separate sums.
    window=u[:,:244]
    dif=u[:,4:248]-2*u[:,8:252]+u[:,12:]
    k=np.vdot(window,dif)/np.vdot(window,window)
    c=np.array([np.einsum('ij,ij->',window,u[:,j:j+244]) for j in (0,4,8,12)])
    assert abs(k-(c[1]-2*c[2]+c[3])/c[0]) < 1e-11
    return k


def test(c):
    assert __debug__
    ids,_=inventory(c)
    pairs=[]
    count=0
    for i in ids[12:]:
        visits=[]
        for arm in ARMS:
            root=PREFIX.format(p=i,a=arm)
            names=[x['name'] for x in read(c/(root+'channels.tsv'))]
            ix=[names.index(k) for k in ('O1','PO3','O2','PO4')]
            raw=np.memmap(c/(root+'eeg.eeg.prefix'),mode='r',dtype='<f4').reshape(-1,73)
            t=starts(c/(root+'events.tsv'))
            x=np.stack([raw[q-307:q-51,ix] for q in t]).astype(float)
            a,b=x[:,:,0]-x[:,:,1], x[:,:,2]-x[:,:,3]
            r=np.array([np.ptp(a,1),np.ptp(b,1)])
            assert np.isfinite(r).all() and r.min()>0
            z=(a-b)[(r<=4*np.median(r,axis=1,keepdims=True)).all(0)]
            count+=len(z)
            spectrum=np.fft.rfft(z,axis=1)
            answers=[]
            for f in FREQ:
                v=z
                if f:
                    Y=spectrum.copy()
                    Y[:,f//2]=0
                    v=np.fft.irfft(Y,n=256,axis=1)
                    phase=np.arange(256)*f*(2*np.pi/512)
                    M=np.stack((np.sin(phase),np.cos(phase)),axis=1)
                    other=z-(M@np.linalg.lstsq(M,z.T,rcond=None)[0]).T
                    np.testing.assert_allclose(v,other,atol=1e-8,rtol=1e-11)
                    assert abs(rates(other)-rates(v))<1e-10
                answers.append(rates(v))
            visits.append(answers)
        pairs.append(np.mean(visits,axis=0))
    vals=np.array(pairs)
    assert len(vals)==28 and count==559
    return dict(post_hoc=True,people=len(vals),windows=count,
                bin_removed_Hz=[None]+FREQ[1:],negative=(vals<0).sum(0).tolist(),
                median_K=np.median(vals,0).tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    print(json.dumps(test(p.parse_args().cache),indent=2))
