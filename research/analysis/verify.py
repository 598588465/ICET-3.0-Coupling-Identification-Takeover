"""Cross-check mathematical and sensor outputs without overwriting them."""
import argparse
from pathlib import Path
import hashlib
import json
import sys
import subprocess
import numpy as np
import bounds
import recheck_bounds
from sensor_test import run
from frequency import test

ROOT=Path(__file__).resolve().parent


def match(x,y):
    if isinstance(x,dict):
        assert x.keys()==y.keys()
        for k in x: match(x[k],y[k])
    elif isinstance(x,list):
        for a,b in zip(x,y,strict=True): match(a,b)
    elif isinstance(x,(int,float)):
        np.testing.assert_allclose(x,y,rtol=1e-9,atol=1e-12)
    else:
        assert x==y


def main(cache):
    if not __debug__: raise RuntimeError('do not use -O')
    assert hashlib.sha256((ROOT/'plan.zh.md').read_bytes()).hexdigest()=='1467561f895dd6fc5f265116854f558c7a906f582c90858639357329c821858a'
    assert bounds.verify()['min_xi']==.05625
    report=recheck_bounds.verify()
    assert report['status']=='PASS'
    print('PASS: exact examples, synthetic tests and LP comparisons',report['random_fixed_LP_comparisons'])
    if cache is None:
        print('SKIP: pass --cache for tests using real EEG')
        return
    r=run(cache)
    match(r,json.loads((ROOT/'results.json').read_bytes()))
    q=json.loads(subprocess.check_output([sys.executable,'-B',str(ROOT/'recheck_sensor.py'),'--cache',str(cache),'--qc']))
    assert q['audit']==dict(visits=80,raw_status_checks=5997,stream_triggers_in_signal=720,tenth_onsets_from_table=80)
    for a,b in [('new_waveforms','additional'),('previous_waveforms','previous')]:
        for z,tag in zip(r[a]['checks'],('primary','short','long','lateral','no_range_cut'),strict=True):
            row=q[b][tag]
            for i,j in [('negative','negative'),('people','n'),('windows','paired_windows'),('lag_samples','h_samples'),
                        ('median_K','median_K'),('median_interval','median_K_ci95'),
                        ('mean_numerator_uV2','mean_numerator_uV2'),('mean_interval','mean_numerator_ci95_uV2')]:
                match(z[i],row[j])
            if 'one_sided_exact' in z: match(z['one_sided_exact'],row['one_sided_p'])
    print('PASS: two EEG implementations, both groups, five settings each')
    qual=q['additional']['qc']
    assert qual['visits_over_95pct_nonDC_power_at_50Hz']==2
    match(qual['pooled_nonDC_power_fraction_50Hz'],.7678478377357134)
    match(qual['visit_fraction_50Hz_median'],.015219716602412234)
    freq=test(cache)
    match(freq['negative'],[19,20,20,14,14,14])
    match(freq['median_K'],[-.000275800125093,-.000330787088085,-.000266617103790,-.0000127689516334,.00000301130472749,-.0000177463361038])
    print('PASS: post hoc spectral checks, fixed selection')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path)
    main(p.parse_args().cache)
