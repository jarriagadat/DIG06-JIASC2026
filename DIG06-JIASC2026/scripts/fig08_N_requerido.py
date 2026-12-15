import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RES = str(ROOT / "resultados") + "/"
FIG = ROOT / "figuras"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif'],'font.size':7,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':0.5,'xtick.labelsize':6.5,'ytick.labelsize':7})
r=pd.read_csv(RES+'resumen_corridas.csv'); r=r[r.metodo_EL=='Bishop'].set_index('corrida')
col={'A1':'#8B1E1E','B1 (N=10^6)':'#1f4e79','B1rho':'#1f4e79','B2a':'#4a90c2','B2b':'#2a9d8f','RLEM iso':'#2a9d8f','RLEM aniso':'#2a9d8f','B3':'#e9a23b','B4a':'#d1495b'}
lab={'B1 (N=10^6)':'B1','B1rho':r'B1$\rho$ (cota)','RLEM iso':'RLEM iso','RLEM aniso':'RLEM aniso','A1':'A'}
order=['B1 (N=10^6)','B1rho','B2a','A1','B2b','RLEM iso','RLEM aniso','B3','B4a']
fig,ax=plt.subplots(figsize=(3.5,2.3))
for i,k in enumerate(order[::-1]):
    nr=max(r.loc[k,'N_req_10pct'],1); nu=r.loc[k,'N']; ok=nu>=nr and r.loc[k,'fallas']>0
    ax.barh(i,nr,color=col[k],alpha=0.85,height=0.6)
    ax.plot(nu,i,'|',color='k',ms=9,mew=1.6)
    ax.text(max(nr,nu)*1.8,i,('✓' if ok else '✗')+f' usado {nu:,.0f}'.replace(',',' '),va='center',fontsize=6.3,family='DejaVu Sans',color='#2e7d32' if ok else '#b03a2e')
ax.set_yticks(range(len(order))); ax.set_yticklabels([lab.get(k,k) for k in order[::-1]])
ax.set_xscale('log'); ax.set_xlim(0.7,3e10); ax.set_xticks([1,1e2,1e4,1e6,1e8])
ax.set_xlabel(r'Simulaciones necesarias para COV$(\hat P_f)$ = 10 %')
fig.tight_layout(pad=0.3); fig.savefig(FIG/'B_N_requerido4.png',dpi=300)
