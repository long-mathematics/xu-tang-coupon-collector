import argparse, json, math
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.special import digamma

def profile(g,m,end=100):
    # W_j=e^h v_j remains polynomially sized, so relative accuracy in the
    # small unfinished fraction is not lost to an absolute ODE tolerance.
    def fun(h,w):
        x=np.exp(-h)*w
        # R(x)=x-f(x) evaluated as a finite polynomial avoids cancellation.
        r=np.zeros(m)
        for k in range(2,g+1):
            r += ((-1)**k*math.comb(g,k)/g)*np.exp(-(k-1)*h)*w**k
        return np.r_[0.,w[:-1]]+r-np.r_[0.,r[:-1]]
    sol=solve_ivp(fun,[0,end],np.ones(m),rtol=2e-12,atol=2e-13,dense_output=True,max_step=.15)
    if not sol.success: raise RuntimeError(sol.message)
    a=math.exp(-np.euler_gamma-digamma(1/g)-math.log(g))
    betas=[]
    for j in range(m):
        betas.append(float(sol.y[j,-1])-sum(betas[k]*end**(j-k)/math.factorial(j-k) for k in range(j)))
    return sol,a,betas

def stats(sol,g,m,n):
    c=m-1; a=math.exp(-np.euler_gamma-digamma(1/g)-math.log(g)); lam=a/math.factorial(c)
    B=math.log(n)+c*math.log(math.log(n)); center=B+math.log(lam)
    def survival(h):
        return -math.expm1(-n*math.exp(-h)*float(sol.sol(h)[-1]))
    end=min(sol.t[-1],center+45)
    mean=quad(survival,0,end,epsabs=2e-10,epsrel=2e-11,points=[center],limit=200)[0]
    second=quad(lambda h:2*h*survival(h),0,end,epsabs=2e-9,epsrel=2e-11,points=[center],limit=200)[0]
    return {'n':n,'g':g,'m':m,'theorem_mean':center+np.euler_gamma,'fluid_mean':mean,'fluid_variance':second-mean*mean}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--constants',action='store_true'); a=p.parse_args()
    for g,m,ns in [(2,2,[1000,30000]),(2,3,[2000]),(3,2,[30000]),(1,2,[1000])]:
        sol,amp,betas=profile(g,m)
        print(json.dumps({'g':g,'m':m,'amplitude':amp,'betas':betas,'beta1_over_a':betas[1]/amp}))
        if not a.constants:
            for n in ns: print(json.dumps(stats(sol,g,m,n)))
