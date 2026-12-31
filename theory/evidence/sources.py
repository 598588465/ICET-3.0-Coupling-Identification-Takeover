"""Download only the selected public files and 48 EEG prefixes. Never upload inputs."""
import csv, requests, threading, hashlib, json, time
from pathlib import Path
import concurrent.futures as cf

def checked(path, urls, sha256, offline):
    if path.exists():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == sha256
        return path
    if offline:
        raise FileNotFoundError('Missing source in offline mode')
    path.parent.mkdir(parents=True, exist_ok=True)
    for url in urls:
        try:
            req = requests.get(url, timeout=60)
            req.raise_for_status()
            if hashlib.sha256(req.content).hexdigest() == sha256:
                path.write_bytes(req.content)
                return path
        except requests.RequestException:
            pass
    raise RuntimeError('Public source unavailable or checksum changed')

def workbook(cache, offline):
    return checked(cache / 'stim' / 'DataS1.xlsx', ['https://journals.plos.org/plosbiology/article/file?type=supplementary&id=10.1371/journal.pbio.1002031.s007', 'https://pmc-oa-opendata.s3.amazonaws.com/PMC4280108.1/pbio.1002031.s007.xlsx'], '01d7f8488f6ab9a811848de65e7d3d7adfa9bb6350a28599a4fbef5ef544267b', offline)

def acquire(cache, no_network):
    global dat, offline, files, pp, arms, loc
    dat = cache / 'percept'
    offline = no_network
    manifest = checked(dat / 'on001810_manifest.json', ['https://data.nemar.org/on001810/v1.0.0/manifest.json'], '7c5260500cf43ef84cb1a44b65707b4142ecbe1458d42b1dfbe83566cbb0f569', offline)
    files = {Path(q['path']).name: q for q in json.loads(manifest.read_bytes()) if q['path'].startswith('sub-') or '/' not in q['path']}
    arms = ['anodalpre', 'anodalpost', 'cathodalpre', 'cathodalpost']
    pp = [int(x[4:6]) for x in files if x.endswith('sessions.tsv') and all((name(int(x[4:6]), a, 'events.tsv') in files for a in arms + ['anodaltDCS', 'cathodaltDCS']))]
    pp = sorted(pp)
    assert len(pp) == 40
    loc = threading.local()
    keys = ['participants.tsv', 'dataset_description.json']
    keys += [name(p, a, 'events.tsv') for p in pp for a in arms]
    keys += [name(p, a, s) for p in pp[:12] for a in arms for s in ['channels.tsv', 'eeg.vhdr']]
    fetch(keys, 6)
    assert json.loads((dat / 'dataset_description.json').read_bytes())['License'] == 'CC0'
    signals = [name(p, a, 'eeg.eeg') for p in pp[:12] for a in arms]
    fetch(signals, 4)
    digests = [hashlib.sha256((dat / f).with_suffix('.partial').read_bytes()).digest() for f in sorted(signals)]
    assert hashlib.sha256(b''.join(digests)).hexdigest() == 'd740ed534068118c20d9b6acd795d4f554d218c4ce3d1fce3902d1d748bcef86'
    return (dat, pp, arms)

def name(p, a, ext):
    return f'sub-{p:02}_ses-{a}_task-attentionalblink_' + ext

def verify(b, f):
    h = hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\x00' + b).hexdigest() if f['checksum_algorithm'] == 'git' else hashlib.new(f['checksum_algorithm'], b).hexdigest()
    assert len(b) == f['size'] and h == f['checksum']

def download(x):
    f = files[x]
    p = dat / x
    if not hasattr(loc, 's'):
        loc.s = requests.Session()
    partial = x.endswith('eeg.eeg')
    if partial:
        evt = read_tsv(x.replace('eeg.eeg', 'events.tsv'))
        start = [int(r['sample']) - 1 for r in evt if r['value'] in ['61463', '61468']]
        n = start[9] * 73 * 4
        assert n <= 24000000
        p = p.with_suffix('.partial')
    if p.exists():
        if partial:
            assert p.stat().st_size == n
        else:
            verify(p.read_bytes(), f)
        return
    if offline:
        raise FileNotFoundError('Input missing in offline mode')
    for i in range(4):
        try:
            hdr = {'Range': f'bytes=0-{n - 1}', 'Accept-Encoding': 'identity'} if partial else {}
            with loc.s.get(f['bytes_url'], headers=hdr, timeout=(12, 50), stream=True) as r:
                if partial:
                    assert r.status_code == 206 and r.headers.get('Content-Range') == f"bytes 0-{n - 1}/{f['size']}"
                r.raise_for_status()
                b = r.content
            if not partial:
                verify(b, f)
            else:
                assert len(b) == n
            p.write_bytes(b)
            return
        except Exception as e:
            if i == 3:
                raise
            time.sleep(i + 1)

def read_tsv(x):
    return list(csv.DictReader((dat / x).read_text(encoding='utf-8-sig').splitlines(), delimiter='\t'))

def fetch(keys, workers=7):
    with cf.ThreadPoolExecutor(workers) as ex:
        fs = {ex.submit(download, x): x for x in keys}
        fail = []
        for j, t in enumerate(cf.as_completed(fs), 1):
            try:
                t.result()
            except Exception as e:
                fail.append(fs[t])
                print('Download error', type(e).__name__, flush=True)
            if j % 50 == 0:
                print(j, '/', len(keys), flush=True)
    print(len(keys) - len(fail), 'of', len(keys))
    assert not fail
