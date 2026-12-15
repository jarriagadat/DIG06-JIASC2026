import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RES = str(ROOT / "resultados") + "/"
FIG = ROOT / "figuras"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif'],'font.size':7,'axes.labelsize':7,
 'xtick.labelsize':6,'ytick.labelsize':6,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':0.5})
base=RES
sc=[('B1','Estático','modelo_B1_LHS/modelo_B1_LHS.csv'),('B2a',r'$k_h=0.1$','modelo_B2a_LHS/modelo_B2a_LHS_resultados.csv'),
('B2b',r'$k_h=0.2$','modelo_B2b_LHS/modelo_B2b_LHS_resultados.csv'),('B3','N. freático alto','modelo_B3_LHS/modelo_B3_LHS_resultados.csv'),
('B4a',r'B3 + $k_h=0.1$','modelo_B4a_LHS/modelo_B4a_LHS_resultados.csv'),('B4b',r'B3 + $k_h=0.2$','modelo_B4b_LHS/modelo_B4b_LHS_resultados.csv')]
cols=['#1f4e79','#4a90c2','#2a9d8f','#e9a23b','#d1495b','#6a040f']
fig,axs=plt.subplots(2,3,figsize=(3.5,2.9),sharex=True,sharey=True)
for a,(s,lab,f),c in zip(axs.flat,sc,cols):
    d=pd.read_csv(base+f).iloc[:,:3]; d.columns=['c','phi','fs']; fail=d.fs<1
    a.scatter(d.c[~fail],d.phi[~fail],s=0.4,c='#c4c4c4',lw=0,rasterized=True)
    a.scatter(d.c[fail],d.phi[fail],s=0.4,c=c,lw=0,rasterized=True)
    pf=100*fail.mean(); t=f'{pf:.1f} %' if 0<pf<100 else f'{pf:.0f} %'
    a.set_title(f'{s}: {lab}\n$\\hat P_f$ = {t}',fontsize=6.5,pad=2)
    a.set_xlim(1,6.2); a.set_ylim(19,41); a.set_xticks([2,4,6]); a.set_yticks([20,30,40])
for a in axs[1]: a.set_xlabel(r"$c'$ (kPa)")
for a in axs[:,0]: a.set_ylabel(r"$\phi'$ (°)")
fig.tight_layout(pad=0.3,h_pad=0.4,w_pad=0.3)
fig.savefig(FIG/'B_scatter_c_phi_6.png',dpi=300)
