#!/usr/bin/env python3
"""Reproduce the refinement audit's checks and, optionally, large tables."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true', help='also run the four large dynamic programs')
    parser.add_argument('--repo', type=Path, help='baseline xu-tang-coupon-collector checkout, for 102 rational comparisons')
    args = parser.parse_args()
    subprocess.run([sys.executable, str(ROOT/'verify_global_mean.py')], check=True)
    subprocess.run([sys.executable, str(ROOT/'fluid_check.py')], check=True)
    with tempfile.TemporaryDirectory(prefix='coupon-refinement-') as tmp:
        executable=Path(tmp)/'exact_dp'
        subprocess.run(['cc','-O3','-Wall','-Wextra',str(ROOT/'exact_dp.c'),'-lm','-o',str(executable)],check=True)
        def solve(n,g,m,replacement=0):
            return json.loads(subprocess.check_output([str(executable),str(n),str(g),str(m),str(replacement)],text=True))
        if args.repo:
            ref=args.repo.resolve()/'scripts'/'exact_moments.py'
            spec=importlib.util.spec_from_file_location('reference',ref)
            reference=importlib.util.module_from_spec(spec)
            spec.loader.exec_module(reference)
            count=0
            for n in range(2,8):
                for g in range(1,min(n,3)+1):
                    for m in (1,2,3):
                        for rep in (0,1):
                            result=solve(n,g,m,rep)
                            mean,var,_=reference.exact_moments(n,m,[0]*g+[1],bool(rep))
                            assert abs(result['mean_scaled']-float(mean)*g/n)<2e-10
                            assert abs(result['variance_discrete_scaled']-float(var)*g*g/n/n)<2e-9
                            count+=1
            print(f'PASS: {count} independent solver comparisons with the baseline rational recursion.',flush=True)
        if args.full:
            for n,g,m in [(1000,2,2),(30000,2,2),(2000,2,3),(30000,3,2)]:
                print(json.dumps(solve(n,g,m)),flush=True)

    import mpmath as mp
    mp.mp.dps=60
    rho=(mp.sqrt(5)-1)/2
    beta_ratio=mp.pi*mp.tan(mp.pi*rho/2)+1-2*mp.euler-2*mp.digamma(rho+1)
    print('Exact-expression g=2 beta1/a:',mp.nstr(beta_ratio,55),flush=True)
    from scipy.integrate import quad
    from scipy.special import digamma
    import numpy as np
    for n in (100,1000,10000):
        L=np.log(2*n)+np.euler_gamma
        exact=(2*(n-1)/(2*n-1))*(digamma(2*n-1)+np.euler_gamma+1/(n-1)+1/n)
        fluid=quad(lambda h:-np.expm1(-2*n/(1+np.exp(h))),0,np.log(n)+45,epsabs=1e-11)[0]
        print(json.dumps({'one_copy_n':n,'exact_minus_fluid':exact-fluid,'leading_error':(1.75-.5*L)/n}),flush=True)


if __name__=='__main__':
    main()
