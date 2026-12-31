"""Reanalyse Data S1, Helfrich et al. (2014), Fig3A and Fig4D."""
import warnings, hashlib
import numpy as np
from scipy.stats import rankdata, spearmanr
from openpyxl import load_workbook
from verify import holm

def arrays(raw):
    assert __debug__
    assert hashlib.sha256(raw.read_bytes()).hexdigest() == '01d7f8488f6ab9a811848de65e7d3d7adfa9bb6350a28599a4fbef5ef544267b'
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore', message='Unknown extension is not supported.*')
        book = load_workbook(raw, data_only=True)
    order0 = ['IN-Sham', 'ANTI-Sham', 'IN-40Hz', 'ANTI-40Hz', 'IN-Post', 'ANTI-Post']
    order1 = ['IN-Sham', 'IN-Stim', 'IN-Post', 'ANTI-Sham', 'ANTI-Stim', 'ANTI-Post']

    def get(name, expect):
        z = list(book[name].values)
        assert [str(s).strip() for s in z[3][:len(expect) + 1]] == ['Subject'] + expect
        rows = np.array([r[:1 + len(expect)] for r in z[4:18]], float)
        assert np.all(rows[:, 0] == np.arange(1, 15)) and np.isfinite(rows).all()
        return rows[:, 1:].T
    Y = get('Fig3A', order0)
    X = get('Fig4D', order1)[[0, 3, 1, 4, 2, 5]]
    assert np.all((Y >= 0) & (Y <= 1)) and np.all((X >= 0) & (X <= 1))
    return (X, Y)
n = 14
signs = 2 * (np.arange(1 << n)[:, None] >> np.arange(n) & 1) - 1
boots = np.random.default_rng(40791).integers(n, size=(20000, n))
perms = np.argsort(np.random.default_rng(93411).random((100000, n)), axis=1)

def pair(x, y):
    d = x - y
    a = d.mean()
    p = (np.abs((signs * d).mean(1)) >= abs(a) - 1e-12).mean()
    lo, hi = np.quantile(d[boots].mean(axis=1), [0.025, 0.975])
    return dict(inphase=x.mean(), anti=y.mean(), average=a, boot_low=lo, boot_high=hi, p_exact=p)

def corr(x, y):
    a = x - x.mean(axis=-1, keepdims=True)
    b = y - y.mean(axis=-1, keepdims=True)
    return (a * b).sum(-1) / np.sqrt((a * a).sum(-1) * (b * b).sum(-1))

def relation(x, y):
    rx = rankdata(x)
    ry = rankdata(y)
    r = corr(rx, ry)
    assert abs(spearmanr(x, y).statistic - r) < 1e-12
    sim = corr(rx[perms], ry)
    pm = (1 + (abs(sim) >= abs(r) - 1e-12).sum()) / (len(sim) + 1)
    lo, hi = np.quantile(corr(rankdata(x[boots], axis=1), rankdata(y[boots], axis=1)), [0.025, 0.975])
    e = []
    f = []
    for j in range(n):
        tr = np.arange(n) != j
        b = np.linalg.lstsq(np.c_[np.ones(n - 1), x[tr]], y[tr], rcond=None)[0]
        e.append((y[j] - b[0] - b[1] * x[j]) ** 2)
        f.append((y[j] - y[tr].mean()) ** 2)
    return dict(rho=r, boot_low=lo, boot_high=hi, p_perm=pm, loo_with_eeg_rmse=np.sqrt(np.mean(e)), loo_mean_rmse=np.sqrt(np.mean(f)), loo_skill=1 - np.mean(e) / np.mean(f))

def run(raw):
    x, y = arrays(raw)
    result = {'n': n}
    for key, q in [('coherence', x), ('motionratio', y)]:
        result[key + '_during'] = pair(q[2], q[3])
        result[key + '_sham'] = pair(q[0], q[1])
        result[key + '_dayadjusted'] = pair(q[2] - q[0], q[3] - q[1])
    result['during'] = relation(x[2] - x[3], y[2] - y[3])
    result['dayadjusted'] = relation(x[2] - x[3] - x[0] + x[1], y[2] - y[3] - y[0] + y[1])
    result['holm'] = holm([result['coherence_during']['p_exact'], result['motionratio_during']['p_exact'], result['during']['p_perm']])
    return result
