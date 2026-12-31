"""Window-level proxies used for the Reteig et al. reanalysis."""
import numpy as np

def reduce(z, n):
    t = np.linspace(-1.0, 1.0, z.shape[-1])
    x = z - z.mean(axis=-1, keepdims=True) - (z @ t)[..., None] * t / (t @ t)
    edges = np.arange(n + 1) * len(t) // n
    return np.add.reduceat(x, edges[:-1], axis=-1) / np.diff(edges)

def vr(z, order, conditional):
    n, m, t = z.shape
    if conditional:
        z = (z - z.mean(-1, keepdims=True)) / np.maximum(z.std(-1, keepdims=True), 1e-12)
    y = z[:, :2, order:].transpose(0, 2, 1)
    a = np.stack([z[:, :, order - j:t - j] for j in range(1, order + 1)], axis=3).transpose(0, 2, 1, 3).reshape(n, t - order, m * order)

    def err(a, b):
        u = np.concatenate([np.ones(a.shape[:2] + (1,)), a], axis=-1)
        e = b - u @ (np.linalg.pinv(u, rcond=1e-12) @ b)
        v = (e * e).sum(axis=1) / (u.shape[1] - u.shape[2] if conditional else u.shape[1])
        return (e, np.maximum(v, 1e-25))
    e, full = err(a, y)
    gain = []
    for target in (0, 1):
        mask = np.arange(m * order) // order != 1 - target
        _, red = err(a[:, :, mask], y[:, :, target:target + 1])
        gain.append(np.log(red[:, 0] / full[:, target]))
    b = np.minimum(*gain)
    eta = np.log(np.maximum(np.std(e[:, :, 0] - e[:, :, 1], axis=-1), 1e-12))
    return np.column_stack([b, eta])

def quality(sig):
    pp = np.ptp(sig, axis=-1)
    return ((pp > 1e-12) & np.isfinite(pp) & (pp <= 4 * np.nanmedian(pp, axis=0))).all(axis=(1, 2))

def zscore(x):
    return (x - x.mean(-1, keepdims=True)) / np.maximum(x.std(-1, keepdims=True), 1e-12)

def fit(a, y):
    am = a.mean(1, keepdims=True)
    ym = y.mean(1, keepdims=True)
    x = a - am
    xt = x.transpose(0, 2, 1)
    b = np.linalg.solve(xt @ x + np.eye(a.shape[-1]) * (a.shape[1] * 0.1), xt @ (y - ym))
    return (b, ym - am @ b)

def measure(r):
    n, k, c, t = r.shape
    assert (k, c) == (3, 3)
    flat = r.reshape(n * k, 3, t)
    original = vr(flat, 2, True)
    w = zscore(flat)
    corr = abs((w[:, 0] * w[:, 1]).mean(1))
    a = np.concatenate([w[:, :, 1:-1], w[:, :, :-2]], axis=1).transpose(0, 2, 1)
    y = w[:, :2, 2:].transpose(0, 2, 1)
    b, _ = fit(a, y)
    B1 = np.minimum(np.linalg.norm(b[:, [0, 3], 1], axis=1), np.linalg.norm(b[:, [1, 4], 0], axis=1))
    v = np.zeros((len(w), 2, 2))
    for val in np.array_split(np.arange(t - 2), 3):
        ix = np.arange(t - 2)
        tr = ix[(ix < val[0] - 2) | (ix > val[-1] + 2)]
        assert len(tr) >= 20
        ts = np.unique(np.r_[tr, tr + 1, tr + 2])
        assert not np.intersect1d(ts, np.r_[val, val + 1, val + 2]).size
        z = flat[:, :, ts]
        u = (flat - z.mean(-1, keepdims=True)) / np.maximum(z.std(-1, keepdims=True), 1e-12)
        X = np.concatenate([u[:, :, 1:-1], u[:, :, :-2]], axis=1).transpose(0, 2, 1)
        Y = u[:, :2, 2:].transpose(0, 2, 1)

        def block(x, y):
            coef, base = fit(x[:, tr], y[:, tr])
            return ((y[:, val] - base - x[:, val] @ coef) ** 2).sum(axis=1)
        v[:, 0] += block(X, Y)
        for j in (0, 1):
            v[:, 1, j] += block(X[:, :, [j, 2, j + 3, 5]], Y[:, :, j:j + 1])[:, 0]
    B2 = np.log(np.maximum(v[:, 1], 1e-23) / np.maximum(v[:, 0], 1e-23)).min(1)
    m = np.median(np.c_[original[:, 0], B1, B2, corr, original[:, 1]].reshape(n, 3, 5), axis=1)
    assert np.isfinite(m).all()
    return m
