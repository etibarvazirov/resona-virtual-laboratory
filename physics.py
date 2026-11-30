import numpy as np
from scipy.linalg import eigh
F=np.arange(100,1401,5)
MODES=np.array([(i,j) for i in range(1,7) for j in range(1,7)])
def basis(x,y):
    return np.sin(np.pi*np.asarray(x)[...,None]*MODES[:,0])*np.sin(np.pi*np.asarray(y)[...,None]*MODES[:,1])
def response(L,W,h,d,force,mass,pos,frequencies=F,seed=0,drift=True):
    rng=np.random.default_rng(seed); frequencies=np.asarray(frequencies)
    D=69e9*h**3/(12*(1-.33**2)); mm=2700*h*L*W/4
    k=D*L*W/4*np.pi**4*((MODES[:,0]/L)**2+(MODES[:,1]/W)**2)**2
    v=basis(*pos); M=mm*np.eye(len(MODES))+mass/1000*np.outer(v,v)
    lam,U=eigh(np.diag(k),M); w=np.sqrt(lam)[:,None]; q=2*np.pi*frequencies[None,:]
    if drift: force=np.clip(np.asarray(force)+rng.normal(0,.025,2),.1,.9); d*=rng.uniform(.8,1.2)
    coeff=U@((U.T@basis(*force))[:,None]/(w*w-q*q+2j*d*w*q))
    x,y=np.meshgrid(np.linspace(0,1,12),np.linspace(0,1,12)); a=np.abs(basis(x.ravel(),y.ravel())@coeff).T.reshape(-1,12,12)
    if drift:
        scale=np.maximum(np.quantile(a,.95,axis=(1,2),keepdims=True),1e-15)
        a=np.maximum(a*rng.uniform(.9,1.1)+rng.normal(0,.01,a.shape)*scale,1e-15)
    return a,np.log10(np.maximum(np.sqrt(np.mean(a*a,axis=(1,2))),1e-15))
def order(r,method,k,seed=42):
    n=len(r); x=np.arange(n); out=[]
    if method=='Random': return np.random.default_rng(seed).permutation(n)[:k]
    s=np.abs(np.gradient(r)); s/=max(s.max(),1e-12); a=r-r.min(); a/=max(a.max(),1e-12)
    for _ in range(k):
        gap=np.min(abs(x[:,None]-np.array(out)),axis=1) if out else np.full(n,n)
        if method=='Even': score=gap.astype(float) if out else -x.astype(float)
        else: score={'Slope':s,'Amplitude':a,'Hybrid':(s+a)/2}[method]*(.3+.7*np.minimum(gap/5,1))
        score[out]=-np.inf; out.append(int(np.argmax(score)))
    return np.array(out)
def score(ref,current):
    delta=current-ref; return float(np.max(np.abs(delta-np.median(delta))))
