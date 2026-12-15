import numpy as np
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RES = str(ROOT / "resultados") + "/"
FIG = ROOT / "figuras"
FIG.mkdir(exist_ok=True)
rng=np.random.default_rng(10116); B=1000; R=20000; d=0.10
print('p      bloques_med  N_med   k_med  sesgo_rel%  COVreal%  COVobjetivo%')
for p in [1e-3,1e-2,3e-2,0.1,0.5,0.76]:
    est=[];Ns=[];ks=[]
    k=np.zeros(R,int); n=np.zeros(R,int); done=np.zeros(R,bool); ph=np.zeros(R); 
    for b in range(1,100000):
        act=~done; k[act]+=rng.binomial(B,p,act.sum()); n[act]+=B
        with np.errstate(divide='ignore',invalid='ignore'):
            pp=k/n; cov=np.sqrt((1-pp)/(n*pp))
        stop=act&(k>0)&(cov<=d)
        ph[stop]=pp[stop]; done|=stop
        if done.all(): break
    print(f'{p:<6g} {np.median(n)/B:>10.0f} {np.median(n):>8.0f} {np.median(k):>6.0f} {100*(ph.mean()/p-1):>9.2f} {100*ph.std()/p:>8.2f}')
