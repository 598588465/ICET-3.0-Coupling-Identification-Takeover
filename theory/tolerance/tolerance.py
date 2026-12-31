"""Two coupled linear modules under fixed differential input. Model units only."""
import csv
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import erf, logit, ndtr, roots_legendre

root = Path(__file__).resolve().parent
r, T = 0.25, 2.0
levels = (0.70, 0.80, 0.90)
Bs = (0.0, 0.25, 0.5, 1.0, 2.0)
sigmas = (0.15, 0.30, 0.60)
modes = ('terminal', 'uniform_time')
grid_d = np.arange(601) / 200


def ms(t, b, sig):
    """Mean per unit input and standard deviation of the difference."""
    k = 1 + 2*b
    return -np.expm1(-k*t)/k, sig*np.sqrt(-np.expm1(-2*k*t)/(2*k))


def calc(d, c, s):
    return ndtr((r-c*d)/s) - ndtr((-r-c*d)/s)


def via_ode(b, sig):
    """Propagate both means and the full covariance in the original coordinates."""
    A = np.array([[-1-b, b], [b, -1-b]])

    def rhs(t, y):
        S = y[2:].reshape(2, 2)
        return np.r_[A@y[:2] + np.r_[.5, -.5],
                     (A@S + S@A.T + .5*sig**2*np.eye(2)).ravel()]

    ode = solve_ivp(rhs, (0., T), np.zeros(6), method='DOP853', dense_output=True,
                    rtol=2e-12, atol=1e-14)
    assert ode.success

    def value(d, t):
        if np.isscalar(t) and t == 0:
            return 1.
        y = ode.sol(t)
        c = y[0] - y[1]
        std = np.sqrt(2*(y[2] + y[5] - y[3] - y[4]))  # sqrt(2) * SD for erf
        return .5*(erf((r-d*c)/std) + erf((r+d*c)/std))

    return value


def getroot(f, q):
    if f(0.) < q:
        return None
    hi = 1.
    while f(hi) > q:
        hi *= 2
    return brentq(lambda x: f(x)-q, 0., hi, xtol=1.e-13)


def save(name, rows):
    with (root/name).open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    if not __debug__:
        raise RuntimeError('Run without -O so that the numerical checks execute.')
    x, w = roots_legendre(512)
    ts = (x+1)*T/2
    x2, w2 = roots_legendre(256)
    ts2 = (x2+1)*T/2
    rows, curves, vals = [], [], {}
    rng = np.random.default_rng(203931)
    n = 150000
    maxdiff = maxz = maxgrid = 0.
    checks = 0
    for sig in sigmas:
        for b in Bs:
            alt = via_ode(b, sig)
            for mode in modes:
                terminal = mode == 'terminal'
                c, s = ms(T if terminal else ts, b, sig)

                def Q(d):
                    y = calc(d, c, s)
                    return float(y) if terminal else float((w@y)/2)

                def verify(d):
                    nonlocal maxdiff
                    v = alt(d, T) if terminal else quad(
                        lambda t: alt(d, t), 0, T, epsrel=2.e-11, epsabs=1.e-11,
                        limit=100)[0]/T
                    maxdiff = max(maxdiff, abs(v-Q(d)))
                    assert abs(v-Q(d)) < 1e-9
                    return v

                start = verify(0.)
                grid = np.array([Q(d) for d in grid_d])
                other = alt(grid_d, T) if terminal else alt(grid_d[:, None], ts2)@w2/2
                errors = abs(grid-other)
                maxgrid = max(maxgrid, errors.max())
                assert errors.max() < 1e-9
                assert np.all((0 <= grid) & (grid <= 1 + 1e-13))
                assert (np.diff(grid) <= 1.e-13).all()
                if b > 0:
                    assert np.all(grid >= vals[(mode, sig)] - 1.e-13)
                if not terminal:
                    assert np.all(grid >= vals[('terminal', sig)] - 1.e-13)
                vals[(mode, sig)] = grid
                curves.extend(dict(readout=mode, b=b, sigma=sig, d=d, Q=p,
                                   Q_ode=v, abs_error_ode=e)
                              for d, p, v, e in zip(grid_d, grid, other, errors))

                for q in levels:
                    v = getroot(Q, q)
                    assert (v is None) == (start < q)
                    mc = z = err = None
                    if v is not None:
                        checks += 1
                        assert abs(Q(v)-q) < 1e-10
                        err = abs(verify(v)-q)
                        # Marginal Gaussian draws test the readout, not the process law.
                        st = T if terminal else T*rng.random(n)
                        cc, ss = ms(st, b, sig)
                        mc = np.mean(np.abs(v*cc + ss*rng.standard_normal(n)) <= r)
                        z = abs(mc-q)/math.sqrt(q*(1-q)/n)
                        maxz = max(maxz, z)
                    rows.append(dict(readout=mode, b=b, sigma=sig, target=q, Q0=Q(0),
                                     status='unattainable' if v is None else 'crossing',
                                     d_star=v, abs_error_ode=err, MC_n=n if v is not None else 0,
                                     MC_at_root=mc, MC_abs_z=z))
    assert maxz < 5 and checks == 60 and len(rows) == 90 and len(curves) == 18030
    for m in modes:
        for sig in sigmas:
            for q in levels:
                roots = [z['d_star'] for z in rows if z['readout'] == m
                         and z['sigma'] == sig and z['target'] == q]
                assert all(y is not None and y > x for x, y in zip(roots, roots[1:])
                           if x is not None)

    # Scale sensitivity: change d from .50 to .60 at b=1 vs 2, sigma=.15.
    block = np.array([[v['Q'] for v in curves if v['readout'] == 'terminal'
                       and v['sigma'] == .15 and v['b'] == b and v['d'] in (.5, .6)]
                      for b in (1., 2.)])
    contrast = np.array([[1., -1.], [-1., 1.]])
    raw = (block*contrast).sum()
    log_odds = (logit(block)*contrast).sum()
    assert raw > 0 > log_odds
    save('tolerance.csv', rows)
    save('curves.csv', curves)
    print('PASS rows', len(rows), 'attainable', checks, 'otherwise', len(rows)-checks)
    print('max |ODE-direct| baseline/roots', maxdiff, 'grid', maxgrid, 'max MC |z|', maxz)
    print('difference in differences (probability, log odds)', raw, log_odds)


if __name__ == '__main__':
    main()
