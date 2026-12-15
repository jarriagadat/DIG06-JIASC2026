import pandas as pd, numpy as np, glob
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RES = str(ROOT / "resultados") + "/"
FIG = ROOT / "figuras"
FIG.mkdir(exist_ok=True)
base=RES
for name,d in [('B2a','modelo_B2a_LHS'),('B2b','modelo_B2b_LHS'),('B3','modelo_B3_LHS')]:
    df=pd.read_csv(glob.glob(base+d+'/*.csv')[0]); c=df.iloc[:,0].values; ph=df.iloc[:,1].values; fs=df[[k for k in df.columns if 'bishop' in k][0]].values
    t=np.tan(np.radians(ph)); X=np.c_[np.ones_like(c),c,t,c*t,c**2]
    b,*_=np.linalg.lstsq(X,fs,rcond=None); f=X@b
    R2=1-((fs-f)**2).sum()/((fs-fs.mean())**2).sum()
    ff=(f<1)&(fs>=1); fsafe=(f>=1)&(fs<1); N=len(fs); k=(fs<1).sum(); ks=(f<1).sum()
    mis=np.r_[fs[ff],fs[fsafe]]
    sd=np.sqrt(k/N*(1-k/N)/N)
    print(f'{name}: R2={R2:.6f} fallas Slide2={k} sustituto={ks} | falsa falla={ff.sum()} falsa estable={fsafe.sum()} neto={ks-k} ({100*(ks-k)/N:+.3f} pp, {100*(ks-k)/k:+.2f} % rel) | |FS-1| max mal clasif={np.abs(mis-1).max() if len(mis) else 0:.4f} | sd MC N=1e4: {100*sd:.3f} pp; max resid {np.abs(fs-f).max():.4f}')
