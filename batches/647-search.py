"""Erdos #647 quick scan: is there n>24 with max_{m<n}(m+tau(m)) <= n+2 ?
Run: python3 647-search.py [N]
Result 2026-12-04: no n in (24, 1_000_000] satisfies it.
That suggests either the answer is No, or any example is >1e6.
"""
import numpy as np, sys, time
def search(N):
    tau=np.zeros(N+1,dtype=np.int32)
    for d in range(1,N+1):
        tau[d::d]+=1
    vals=np.arange(N+1)+tau
    pref=np.maximum.accumulate(vals)
    return [int(n) for n in range(25,N+1) if pref[n-1] <= n+2]

if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 1_000_000
    t0=time.time()
    f=search(N)
    print(f"N={N} found={f[:20]} time={time.time()-t0:.1f}s")
