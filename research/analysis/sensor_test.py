"""Pre-stimulation sensor diagnostic. No trial-level or participant-level output."""
import argparse, json, math, re
from pathlib import Path
import numpy as np
from scipy.stats import binomtest
from get_eeg import inventory, ARMS, PREFIX, read, starts, digest, HERE

PRIMARY = ('O1','PO3','O2','PO4')
ALTERNATE = ('PO7','P7','PO8','P8')
TESTS = ((PRIMARY,4,True),(PRIMARY,2,True),(PRIMARY,8,True),
         (ALTERNATE,4,True),(PRIMARY,4,False))


def visit(cache,root,checks):
    meta=read(cache/(root+'channels.tsv'))
    head=(cache/(root+'eeg.vhdr')).read_text(encoding='utf-8-sig')
    names=re.findall(r'^Ch\d+=([^,]+),,1\s*$',head,re.M)
    assert all(key in head for key in ('NumberOfChannels=73','DataOrientation=MULTIPLEXED','BinaryFormat=IEEE_FLOAT_32','DataFile='+root+'eeg.eeg'))
    assert math.isclose(float(re.search(r'SamplingInterval=(.*)',head)[1])*512,1e6)
    assert len(names)==73 and names[-1]=='Status' and names==[x['name'] for x in meta]
    path=cache/(root+'eeg.eeg.prefix')
    length,sha,error=checks[root]
    assert not error and path.stat().st_size==length and digest(path.read_bytes())==sha
    data=np.fromfile(path,dtype='<f4').reshape(-1,73)
    r=np.array(starts(cache/(root+'events.tsv')))
    assert len(r)==10 and r[-1]==len(data) and np.all(np.diff(r)>307) and r[0]>=307
    # The last trigger itself is the first omitted sample in the prefix.
    v=[int(t['value']) for t in read(cache/(root+'events.tsv')) if t['type']=='STATUS' and int(t['value']) in (61463,61468)][:9]
    assert np.array_equal(data[r[:-1],-1].astype('i8') & 65535,v)
    x=data[r[:,None]+np.arange(-307,-51)].astype(float)
    ans=[]
    for channels,h,cut in TESTS:
        idx=[names.index(k) for k in channels]
        if not all(meta[i]['status']=='good' and float(meta[i]['sampling_frequency'])==512 and meta[i]['units']=='uV' for i in idx):
            ans.append(None)
            continue
        a,b,c,d=idx
        left=x[:,:,a]-x[:,:,b]
        right=x[:,:,c]-x[:,:,d]
        ptp=np.array([np.ptp(side,axis=1) for side in (left,right)])
        ok=(np.isfinite(ptp)&(ptp>0)).all(0)
        if cut and ok.any():
            ok &= (ptp<=4*np.median(ptp[:,ok],axis=1)[:,None]).all(0)
        if ok.sum()<6:
            ans.append(None)
            continue
        z=(left-right)[ok]
        n,w=len(z),256-3*h
        u=z-z.mean(0)
        cv=np.array([(u[:,:w]*u[:,j*h:j*h+w]).sum()/((n-1)*w) for j in range(4)])
        i,l=np.triu_indices(n,1)
        q=z[i]-z[l]
        cross=np.array([(q[:,:w]*q[:,j*h:j*h+w]).sum()/(n*(n-1)*w) for j in range(4)])
        np.testing.assert_allclose(cv,cross,rtol=2e-11,atol=2e-11)
        num=cv[1]-2*cv[2]+cv[3]
        assert cv[0]>0
        ans.append((n,num/cv[0],num))
    return ans


def describe(pair,config):
    ch,h,cut=config
    info=dict(montage=list(ch),lag_samples=h,ptp_rule=cut,people=len(pair))
    if not pair: return info
    x=np.asarray(pair)
    k,num=x[:,:,1:].mean(axis=1).T
    n=len(k)
    count=int((k<0).sum())
    idx=np.random.default_rng(31465).integers(n,size=(20000,n))
    def ci(a):
        return np.quantile(a,[.025,.975]).tolist()
    info.update(windows=int(x[:,:,0].sum()),negative=count,zero=int((k==0).sum()),
                median_K=float(np.median(k)),median_interval=ci(np.median(k[idx],1)),
                mean_numerator_uV2=float(num.mean()),mean_interval=ci(num[idx].mean(1)))
    if config==TESTS[0] and n>=20:
        p=float(binomtest(count,n,.5,alternative='greater').pvalue)
        assert abs(p-sum(math.comb(n,i) for i in range(count,n+1))/2**n)<1e-13
        info['one_sided_exact']=p
    return info


def run(cache):
    assert __debug__
    ids,_=inventory(cache)
    checks={root:item for root,*item in json.loads((cache/'files.json').read_bytes())}
    result={'schema':1,'manifest_prefix_bytes':sum(v[0] for v in checks.values()),
            'prefix_digests_combined':digest(''.join(str(v[1]) for _,v in sorted(checks.items())).encode())}
    for key,group in [('new_waveforms',ids[12:]),('previous_waveforms',ids[:12])]:
        all_pairs=[[] for _ in TESTS]
        missing=0
        for i in group:
            roots=[PREFIX.format(p=i,a=a) for a in ARMS]
            if any(checks[root][-1] for root in roots):
                missing+=1
                continue
            for j,vals in enumerate(zip(*(visit(cache,r,checks) for r in roots))):
                if None not in vals: all_pairs[j].append(vals)
        result[key]=dict(eligible=len(group),incomplete_downloads=missing,checks=[describe(pair,t) for pair,t in zip(all_pairs,TESTS)])
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--out',type=Path,default=HERE/'results.json')
    a=p.parse_args()
    output=run(a.cache)
    a.out.write_text(json.dumps(output,indent=2,allow_nan=False)+'\n',encoding='utf8')
    for key in ('new_waveforms','previous_waveforms'):
        print(key,output[key]['checks'][0])
