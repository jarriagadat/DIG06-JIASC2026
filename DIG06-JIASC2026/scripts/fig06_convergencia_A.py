import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RES = str(ROOT / "resultados") + "/"
FIG = ROOT / "figuras"
FIG.mkdir(exist_ok=True)
fam='Inter' if any('Inter' in f.name for f in fm.fontManager.ttflist) else 'DejaVu Sans'
plt.rcParams.update({'font.family':fam,'font.size':13,'axes.spines.top':False,'axes.spines.right':False})
base=RES
def run(d):
    df=pd.read_csv(base+d+'/'+d+'_resultados.csv'); f=df[[c for c in df.columns if 'bishop' in c][0]].values
    n=np.arange(1,len(f)+1); return n,100*np.cumsum(f<1)/n
p=0.2695; n=np.arange(1,1001); h=196*np.sqrt(p*(1-p)/n)
nreq=(1-p)/(0.01*p)
fig,ax=plt.subplots(figsize=(7.5,4.3))
ax.fill_between(n,100*p-h,100*p+h,color='#e6e6e6',alpha=0.8,label='Banda MC teórica 95 %')
n2,p2=run('modelo_A2'); n1,p1=run('modelo_A1')
ax.plot(n2,p2,color='#e07b45',lw=1.6,label=f'MC (A2) → {p2[-1]:.1f} %')
ax.plot(n1,p1,color='#2f6db5',lw=1.6,label=f'LHS (A1) → {p1[-1]:.1f} %')
ax.axhline(26.95,color='k',ls='--',lw=1.2,label='Exacta 26.95 %')
ax.axvline(nreq,color='#8B1E1E',ls=':',lw=1.6)
ax.text(nreq+12,55,r'$N_{req}\approx$'+f'{nreq:.0f}\n(COV 10 %)',color='#8B1E1E',fontsize=12,va='top')
ax.set_ylim(0,60); ax.set_xlabel('Número de simulaciones n'); ax.set_ylabel(r'$P_f$ (%)')
ax.legend(frameon=False,loc='upper right')
fig.tight_layout(); fig.savefig(FIG/'A1_A2_convergencia_MC_vs_LHS2.png',dpi=200)
