import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RES = str(ROOT / "resultados") + "/"
FIG = ROOT / "figuras"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif'],'font.size':8,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':0.5})
r=pd.read_csv(RES+'resumen_corridas.csv')
order=['A1','A2','B1','B1 (N=10^6)','B1rho','B2a','B2b','RLEM iso N=100','RLEM iso','RLEM aniso','B3','B4a','B4b']
lab={'B1 (N=10^6)':r'B1 ($N=10^6$)','B1rho':r'B1$\rho$','RLEM iso N=100':r'B2b RLEM iso ($N=100$)','RLEM iso':'B2b RLEM iso','RLEM aniso':'B2b RLEM aniso'}
col={'A':'#8B1E1E','B1':'#1f4e79','B2a':'#4a90c2','B2b':'#2a9d8f','RLEM':'#2a9d8f','B3':'#e9a23b','B4':'#d1495b'}
def c(n):
    for k in ['RLEM','B2a','B2b','B3','B4','B1','A']:
        if k in n: return col[k]
fig,ax=plt.subplots(figsize=(6.2,4.2))
for i,n in enumerate(order[::-1]):
    for m,dy,mk in [('Bishop',0.15,'o'),('Morgenstern-Price',-0.15,'s')]:
        row=r[(r.corrida==n)&(r.metodo_EL==m)].iloc[0]; y=i+dy; cc=c(n)
        p,lo,hi=row.Pf_pct,row.IC_lo_pct,row.IC_hi_pct
        if row.fallas==0:
            ax.annotate('',xy=(hi/6,y),xytext=(hi,y),arrowprops=dict(arrowstyle='->',color=cc,lw=1))
            ax.plot(hi,y,'|',color=cc,ms=7)
        else:
            if n=='A2' and m!='Bishop': p=258/999*100
            ax.plot([max(lo,1e-4),hi],[y,y],color=cc,lw=1.2)
            ax.plot(p,y,mk,color=cc,mfc=cc if m=='Bishop' else 'white',ms=5)
ax.set_yticks(range(len(order))); ax.set_yticklabels([lab.get(n,n) for n in order[::-1]])
ax.set_xscale('log'); ax.set_xlim(1e-4,150); ax.set_xlabel(r'$\hat P_f$ (%) con IC de Wilson al 95 %')
ax.grid(True,axis='x',which='major',lw=0.3,alpha=0.5)
from matplotlib.lines import Line2D
h=[Line2D([],[],color='0.3',marker='o',ls='-',ms=5),Line2D([],[],color='0.3',marker='s',mfc='white',ls='-',ms=5),Line2D([],[],color='0.3',marker='|',ls='',ms=7)]
ax.legend(h,['Bishop','Morgenstern–Price','0 fallas: límite superior'],frameon=False,loc='upper left',fontsize=7)
ax.set_title('Probabilidad de falla en las 13 corridas de Slide2',fontsize=9,loc='left')
fig.tight_layout(); fig.savefig(FIG/'resumen_Pf_corridas.png',dpi=300)
