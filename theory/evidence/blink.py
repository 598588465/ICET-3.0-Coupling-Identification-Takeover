"""Reteig et al. (2022): within-visit pre/post, then anodal minus cathodal."""
import numpy as np
import re
from scipy.stats import spearmanr
from measures import measure, reduce, quality
from sources import name, read_tsv, acquire

def events(p, a):
    path = name(p, a, 'events.tsv')
    sig = []
    for r in read_tsv(path):
        if r['type'] != 'STATUS':
            continue
        value = int(r['value']) - 61440
        s = int(r['sample']) - 1
        assert abs(s / 512 - float(r['onset'])) < 0.0002
        sig.append((value, s))
    ix = [i for i, (v, s) in enumerate(sig) if v in (23, 28)]
    assert np.all(np.diff([s for _, s in sig]) >= 0)
    result = []
    errors = 0
    for j, i in enumerate(ix):
        v, s = sig[i]
        q = [k for k, x in sig[i:i + 7]]
        if len(q) != 7 or q[1:5] != [31, 32, 40, 50] or q[5] not in [60, 61] or (q[6] not in [70, 71]):
            continue
        if abs((sig[i + 2][1] - sig[i + 1][1]) / 512 - (v - 20) * 11 / 120) > 0.02:
            errors += 1
            continue
        result.append((j, s, v - 20, q[5] - 60, q[6] - 70))
    return (np.array(result), len(ix), errors, sig)

def infer(ar):
    r = np.array(ar)
    avg = r.mean(0)
    contrast = r[:, 1] - r[:, 0] - (r[:, 3] - r[:, 2])
    boot = np.random.default_rng(919730).integers(len(r), size=(10000, len(r)))
    ci = np.quantile(contrast[boot].mean(1), [0.025, 0.975])
    return dict(people=len(r), **dict(zip(arms, avg)), effect=contrast.mean(), lo=ci[0], hi=ci[1])

def aggregate(samples, metrics, tag):
    labels = list(samples)
    order = {int(s['participant_id'][-2:]): s['tDCS_on_first_day'] for s in read_tsv('participants.tsv')}
    rows = []
    effects = {}
    for k, v in metrics.items():
        mat = np.array([[[v(tab[tab[:, 2] == lag]) for lag in (3, 8)] for tab in samples[p]] for p in labels])
        for l, q in [('short', mat[:, :, 0]), ('long', mat[:, :, 1]), ('equal', mat.mean(2))]:
            if tag == 'eeg' and l != 'equal':
                continue
            effects[k, l] = q[:, 1] - q[:, 0] - (q[:, 3] - q[:, 2])
            for seq in ['all', 'anodal', 'cathodal'] if k == 'both' and tag == 'behavior' and (l == 'short') else ['all']:
                a = q[[seq == 'all' or order[p] == seq for p in labels]]
                if len(a):
                    rows.append(dict(analysis=tag, outcome=k, lag=l, first_visit=seq, **infer(a)))
    return (rows, effects)
    return effects

def behavior():
    manifest_arms = {}
    total = eligible = timing = 0
    counts = {}
    secondary = []
    for p in pp:
        block = []
        for a in arms:
            r, n, err, s = events(p, a)
            text = ' '.join(re.findall('STATUS\\t(\\d+)', (dat / name(p, a, 'events.tsv')).read_text(encoding='utf-8-sig')))
            matched = re.findall('6146([38]) 61471 61472 61480 61490 6150([01]) 6151([01])', text)
            assert np.array_equal(np.asarray(matched, int), r[:, 2:])
            total += n
            eligible += len(r)
            timing += err
            assert min(((r[:, 2] == l).sum() for l in (3, 8))) >= 10
            for l in (3, 8):
                counts[f'{a}_{l}'] = counts.get(f'{a}_{l}', 0) + (r[:, 2] == l).sum()
            block.append(r)
        manifest_arms[p] = block
    print('behavior', len(manifest_arms), total, eligible, timing, flush=True)
    rows, _ = aggregate(manifest_arms, dict(both=lambda a: (a[:, 3] * a[:, 4]).mean()), 'behavior')
    return (rows, dict(available_people=len(pp), nominal_streams=total, paired_answers=eligible, lag_mismatch=timing, counts={k: int(v) for k, v in counts.items()}))

def waves(p, a):
    h = (dat / name(p, a, 'eeg.vhdr')).read_text(encoding='utf-8-sig')
    assert all((t in h for t in ['NumberOfChannels=73', 'DataOrientation=MULTIPLEXED', 'BinaryFormat=IEEE_FLOAT_32', 'SamplingInterval=1.953125e+03']))
    names = re.findall('^Ch\\d+=([^,]+),,1\\s*$', h, flags=re.M)
    assert len(names) == 73 and names[-1] == 'Status'
    info = read_tsv(name(p, a, 'channels.tsv'))
    use = 'O1 PO3 O2 PO4 PO7 P7 PO8 P8 P3 P4 C3 CP3 C4 CP4'.split()
    assert all((info[names.index(o)]['name'] == o and float(info[names.index(o)]['sampling_frequency']) == 512 for o in use))
    if any((info[names.index(o)]['status'] != 'good' for o in use)):
        return (None, 0, 0)
    q = (dat / name(p, a, 'eeg.eeg')).with_suffix('.partial')
    raw = np.fromfile(q, '<f4').reshape(-1, 73)
    r, n, err, sig = events(p, a)
    status = raw[:, -1].astype('i8') & 65535
    ev = [(i, 61440 + v) for v, i in sig if i < len(raw)]
    assert all((status[i] == v for i, v in ev))
    r = r[r[:, 0] < 10]
    assert r[:, 1].max() <= len(raw) and r[:, 1].min() >= 307
    x = raw[r[:, 1, None] + np.arange(-307, -51)].transpose(0, 2, 1).astype(float)

    def d(a, b):
        return x[:, names.index(a)] - x[:, names.index(b)]
    c = (d('C3', 'CP3') + d('C4', 'CP4')) / 2
    sig = np.stack([np.stack([d(s, t), d(u, v), c], axis=1) for s, t, u, v in [('O1', 'PO3', 'O2', 'PO4'), ('PO7', 'P7', 'PO8', 'P8'), ('PO3', 'P3', 'PO4', 'P4')]], axis=1)
    mask = quality(sig)
    assert mask.sum()
    y = measure(reduce(sig[mask], 50))
    return (np.c_[r[mask], y], len(ev), len(r) - int(mask.sum()))

def neural():
    blocks = {}
    dec = 0
    total = 0
    preliminary = 0
    for p in pp[:12]:
        if not all(((dat / name(p, a, 'eeg.eeg')).with_suffix('.partial').exists() for a in arms)):
            raise FileNotFoundError('missing EEG file, fetch first')
        z = []
        for a in arms:
            tab, k, d = waves(p, a)
            z.append(tab)
            total += k
            dec += d
            if tab is not None:
                preliminary += len(tab)
        if all((t is not None and len(t) >= 5 and (len(np.unique(t[:, 2])) == 2) for t in z)):
            blocks[p] = z
    print(len(blocks), 'participants', sum((len(t) for v in blocks.values() for t in v)), 'eligible', total, 'marker checks', dec, 'quality excluded', flush=True)
    metrics = {'both': lambda q: (q[:, 3] * q[:, 4]).mean()}
    for j, k in enumerate(['B0', 'B1', 'B2', 'R', 'eta']):
        metrics[k] = lambda q, j=j: q[:, 5 + j].mean()
    rows, differences = aggregate(blocks, metrics, 'eeg')
    res = dict(planned_eeg_people=12, participants=len(blocks), marker_checks=total, quality_excluded=dec, valid_before_pairing=preliminary, paired_windows=sum((len(t) for v in blocks.values() for t in v)))
    if len(blocks) >= 6:
        b = differences['B1', 'equal']
        both = differences['both', 'equal']
        res['B1_correct_spearman'] = float(spearmanr(b, both).statistic)
        loo = [float(spearmanr(np.delete(b, j), np.delete(both, j)).statistic) for j in range(len(b))]
        res['leave_one_out_range'] = [min(loo), max(loo)]
    return (rows, res)

def run(cache, offline):
    global dat, pp, arms
    dat, pp, arms = acquire(cache, offline)
    b, stats = behavior()
    e, e_stats = neural()
    stats.update(e_stats)

    def extract(row):
        return {k: v for k, v in row.items() if k not in ['analysis', 'outcome', 'lag', 'first_visit']}
    behavior_results = {x['lag'] if x['first_visit'] == 'all' else x['first_visit']: extract(x) for x in b}
    neural_results = {x['outcome']: extract(x) for x in e}
    return dict(behavior=behavior_results, eeg=neural_results, audit=stats)
