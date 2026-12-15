import pandas as pd, numpy as np, matplotlib, glob
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RES = str(ROOT / "resultados") + "/"
FIG = ROOT / "figuras"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif'],'font.size':7})
base=RES
runs=[('B1','modelo_B1_LHS','#1f4e79'),(r'B1$\rho$','modelo_B1rho_LHS','#1f4e79'),('B2a','modelo_B2a_LHS','#4a90c2'),('B2b','modelo_B2b_LHS','#2a9d8f'),
      ('B2b RLEM iso','modelo_B2b_RLEM_N1000','#2a9d8f'),('B2b RLEM aniso','modelo_B2b_RLEM_N1000_aniso','#2a9d8f'),('B3','modelo_B3_LHS','#e9a23b'),('B4a','modelo_B4a_LHS','#d1495b'),('B4b','modelo_B4b_LHS','#d1495b')]
x=np.linspace(0.35,2.2,600); fig,ax=plt.subplots(figsize=(3.5,2.55)); gap=1.0
for i,(n,d,c) in enumerate(runs):
    df=pd.read_csv(glob.glob(base+d+'/*.csv')[0]); f=df[[k for k in df.columns if 'bishop' in k][0]].values
    y=gaussian_kde(f)(x); y=y/y.max()*1.2; off=(len(runs)-1-i)*gap
    ax.fill_between(x,off,off+y,color=c,alpha=0.25,lw=0,zorder=2*i)
    m=x<1; ax.fill_between(x[m],off,off+y[m],color=c,alpha=0.85,lw=0,zorder=2*i+1)
    ax.plot(x,off+y,color=c,lw=0.8,zorder=2*i+1); ax.plot([x[0],x[-1]],[off,off],color='0.8',lw=0.5,zorder=0)
    p=(f<1).mean()*100; s=(f'{p:.1f} %' if p<99.95 else '100 %') if p>=0.1 else '< 0.04 %'
    ax.text(0.33,off+0.1,n,ha='right',va='bottom',fontsize=7,color=c)
    ax.text(2.22,off+0.1,s,ha='left',va='bottom',fontsize=7,color=c)
ax.axvline(1,color='k',ls='--',lw=0.8,zorder=50); ax.text(1.0,len(runs)*gap+0.75,'FS = 1',ha='center',fontsize=6.5)
ax.text(2.22,len(runs)*gap+0.75,r'$\hat P_f$',ha='left',fontsize=7)
ax.set_yticks([]); [ax.spines[s].set_visible(False) for s in ['left','top','right']]
ax.set_xlim(0.35,2.2); ax.set_xlabel('Factor de seguridad (Bishop)')
fig.tight_layout(); fig.savefig(FIG/'B_ridgeline_FS.png',dpi=300,bbox_inches='tight')
