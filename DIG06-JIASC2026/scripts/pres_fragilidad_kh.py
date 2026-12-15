import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RES = str(ROOT / "resultados") + "/"
FIG = ROOT / "figuras"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif'],'font.size':8,'axes.labelsize':8,
 'xtick.labelsize':7,'ytick.labelsize':7,'legend.fontsize':7,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':0.6})
N=10000; z=1.96
def wil(k,n):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return 100*(c-h),100*(c+h)
kh=np.array([0,0.1,0.2])
series=[('Nivel freático normal (B1, B2a, B2b)',[0,319,5081],'#1f4e79','o',['B1','B2a','B2b']),
        ('Nivel freático alto (B3, B4a, B4b)',[7608,9988,10000],'#d1495b','s',['B3','B4a','B4b'])]
fig,ax=plt.subplots(figsize=(3.5,2.5))
for lab,k,c,mk,names in series:
    k=np.array(k); p=100*k/N; lo,hi=wil(k,N)
    ax.errorbar(kh,p,yerr=[np.clip(p-lo,0,None),np.clip(hi-p,0,None)],color=c,marker=mk,ms=4,lw=1,ls='--',capsize=2,label=lab)
    off={'B1':(6,5),'B2a':(6,-10),'B2b':(-62,4),'B3':(6,-11),'B4a':(-10,6),'B4b':(-10,6)}
    for x,y,nm in zip(kh,p,names):
        ax.annotate(f'{nm}: {y:.1f} %' if 0<y<100 else f'{nm}: {y:.0f} %',(x,y),textcoords='offset points',
                    xytext=off[nm],fontsize=6.5,color=c)
ax.set_xlabel(r'Coeficiente sísmico horizontal $k_h$'); ax.set_ylabel(r'$P(F\,|\,k_h)$ (%)')
ax.set_xticks(kh); ax.set_xlim(-0.015,0.23); ax.set_ylim(-5,110); ax.grid(True,lw=0.3,alpha=0.5)
ax.legend(frameon=False,loc='center left',bbox_to_anchor=(0.0,0.42),fontsize=6.5)
fig.tight_layout(pad=0.3); fig.savefig(FIG/'B_fragilidad_kh.png',dpi=300)
