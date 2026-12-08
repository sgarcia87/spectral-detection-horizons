"""Finite construction of a separated subsequence by capacity per height cell."""
import gzip,hashlib,sys,json,math
from pathlib import Path
import numpy as np
from scipy.special import lambertw
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da'
with gzip.open(p,'rt') as f: r=np.loadtxt(f)
assert r.size==2001052 and np.all(np.diff(r)>0)
def quantile(j):
    return 2*np.pi*np.exp(1+lambertw((j-.5-7/8)/np.e).real)
q=quantile(np.arange(1,len(r)+1,dtype=float))
s=q.copy()
squares=np.arange(2,math.isqrt(len(q)-1)+1)**2
s[squares]=s[squares-1]
double=np.repeat(q[1::2],2)
def run(t,H,d,mode):
    # mark the right end of each original small gap, once globally
    threshold=1/(1+t[1:]) if mode=='power1' else .5/np.log(t[1:]/(2*np.pi))
    bad=np.r_[False,np.diff(t)<threshold]
    v=t[~bad]
    assert np.all(np.diff(v)>0)
    assert np.all(np.diff(v)>= (1/(1+v[1:]) if mode=='power1' else .5/np.log(v[1:]/(2*np.pi))))
    e=np.arange(4*H,math.floor(t[-1]/H)*H+1,H)
    lo=np.searchsorted(v,e)
    full=np.searchsorted(t,e)
    wanted=q/d
    qi=np.searchsorted(wanted,e)
    c=np.diff(lo); demand=np.diff(qi)
    w=c-demand
    match=0;worst=0.
    for a,b,n,j in zip(lo[:-1],lo[1:],demand,qi[:-1]):
        if b-a<n: continue
        target=wanted[j:j+n]
        selected=v[a:a+n]
        worst=max(worst,float(np.max(np.abs(target-selected),initial=0)))
        match+=int(n)
    assert worst<=H
    return dict(bin_width=H,density=d,threshold=mode,cells=len(c),cells_failed=int((w<0).sum()),
            excluded_original_edges=int(bad.sum()),min_capacity_margin=int(w.min()),
            maximum_excluded_in_cell=int((np.diff(full)-c).max()),matched=match,
            max_displacement_in_successful_cells=worst)
out={
    'real':[run(r,256,.95,'power1'),run(r,256,.95,'sensitivity')],
    'sparse_duplicate':[run(s,256,.95,'power1')],
    'dense_duplicate':[run(double,256,.95,'power1'),run(double,256,.49,'power1')],
}
assert out['real'][0]['cells_failed']==out['sparse_duplicate'][0]['cells_failed']==0
assert out['dense_duplicate'][0]['cells_failed']==out['dense_duplicate'][0]['cells']
assert out['dense_duplicate'][1]['cells_failed']==0
print(json.dumps(out,indent=2))
