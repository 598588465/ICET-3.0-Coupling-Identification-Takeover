"""Get only the CC0 prefixes needed for the local sensor check. No subject files in outputs."""
import argparse, csv, hashlib, json, time, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests

HERE = Path(__file__).resolve().parent
HOST = 'https://data.nemar.org/on001810/v1.0.0/'
ARMS = ('anodalpre', 'cathodalpre')
PREFIX = 'sub-{p:02}_ses-{a}_task-attentionalblink_'
MH = '7c5260500cf43ef84cb1a44b65707b4142ecbe1458d42b1dfbe83566cbb0f569'
loc = threading.local()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    with path.open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def starts(path):
    return [int(t['sample'])-1 for t in read(path) if t['type']=='STATUS' and int(t['value']) in (61463,61468)][:10]


def inventory(cache):
    man = cache / 'manifest.json'
    if not man.exists():
        raise FileNotFoundError('Run get_eeg.py first')
    assert digest(man.read_bytes()) == MH
    files = {Path(e['path']).name:e for e in json.loads(man.read_bytes()) if e['path'].startswith('sub-') or '/' not in e['path']}
    ids = sorted(int(x[4:6]) for x in files if x.endswith('sessions.tsv') and
                 all(PREFIX.format(p=int(x[4:6]),a=a)+'events.tsv' in files
                     for a in ('anodalpre','anodalpost','anodaltDCS','cathodalpre','cathodalpost','cathodaltDCS')))
    assert len(ids) == 40 and len(set(ids)) == 40
    return ids,files


def fetch(cache,prev,workers):
    assert __debug__
    cache.mkdir(exist_ok=True,parents=True)
    m = cache / 'manifest.json'
    if not m.exists():
        if prev and (prev/'on001810_manifest.json').exists():
            raw=(prev/'on001810_manifest.json').read_bytes()
        else:
            r=requests.get(HOST+'manifest.json',timeout=55)
            r.raise_for_status()
            raw=r.content
        assert digest(raw)==MH
        m.write_bytes(raw)
    ids,files=inventory(cache)
    def item(key,limit):
        path=cache/(key+'.prefix' if limit else key)
        old=prev/(Path(key).with_suffix('.partial') if limit else key) if prev else None
        f=files[key]
        def valid(b):
            if limit:
                assert len(b)==limit
            else:
                h=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest() if f['checksum_algorithm']=='git' else hashlib.new(f['checksum_algorithm'],b).hexdigest()
                assert len(b)==f['size'] and h==f['checksum']
        if path.exists():
            b=path.read_bytes()
            valid(b)
            return b
        if old and old.exists():
            b=old.read_bytes()
            valid(b)
            path.write_bytes(b)
            return b
        if not hasattr(loc,'s'): loc.s=requests.Session()
        url=f['bytes_url']
        assert url.startswith(HOST)
        for retry in range(4):
            try:
                hdr={'Range':f'bytes=0-{limit-1}', 'Accept-Encoding':'identity'} if limit else {}
                with loc.s.get(url,timeout=(10,40),stream=True,headers=hdr) as r:
                    r.raise_for_status()
                    if limit:
                        if r.status_code!=206 or r.headers.get('Content-Range')!=f"bytes 0-{limit-1}/{f['size']}":
                            raise ValueError('Unusable range '+str(r.status_code))
                    b=r.content
                    valid(b)
                    path.write_bytes(b)
                    return b
            except Exception as err:
                if retry==3: raise
                time.sleep(2**retry)
    assert json.loads(item('dataset_description.json',0))['License']=='CC0'
    def pull(arg):
        p,a=arg
        root=PREFIX.format(p=p,a=a)
        try:
            for name in ('events.tsv','channels.tsv','eeg.vhdr'):
                item(root+name,0)
            ev=starts(cache/(root+'events.tsv'))
            assert len(ev)==10 and ev[0]>307
            limit=ev[-1]*73*4
            assert 0<limit<=min(120_000_000,files[root+'eeg.eeg']['size'])
            data=item(root+'eeg.eeg',limit)
            return (root,limit,digest(data),None)
        except Exception as e:
            return (root,0,None,str(type(e).__name__)+' '+str(e)[:105])
    tasks=[(i,a) for i in ids for a in ARMS]
    done=[]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for n,entry in enumerate(pool.map(pull,tasks),1):
            if entry[3]: print('Missing:',entry[0],entry[3],flush=True)
            if n%10==0: print(n,'/',len(tasks),flush=True)
            done.append(entry)
    (cache/'files.json').write_text(json.dumps(done,indent=1),encoding='utf8')
    print('total',sum(i[1] for i in done),'missing',sum(i[1]==0 for i in done))


if __name__=='__main__':
    opt=argparse.ArgumentParser(description=__doc__)
    opt.add_argument('--cache',type=Path,required=True)
    opt.add_argument('--previous',type=Path)
    opt.add_argument('--workers',default=5,type=int)
    args=opt.parse_args()
    if args.cache.resolve().is_relative_to(HERE):opt.error('Please use a cache outside this report')
    fetch(args.cache,args.previous,args.workers)
