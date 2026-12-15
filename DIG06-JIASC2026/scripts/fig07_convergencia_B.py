import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RES = str(ROOT / "resultados") + "/"
FIG = ROOT / "figuras"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif'],'font.size':8,'axes.labelsize':8,
 'xtick.labelsize':7,'ytick.labelsize':7,'legend.fontsize':7,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':0.6})
base=RES
sc=[('B1','modelo_B1_LHS/modelo_B1_LHS.csv'),('B2a','modelo_B2a_LHS/modelo_B2a_LHS_resultados.csv'),
('B2b','modelo_B2b_LHS/modelo_B2b_LHS_resultados.csv'),('B3','modelo_B3_LHS/modelo_B3_LHS_resultados.csv'),
('B4a','modelo_B4a_LHS/modelo_B4a_LHS_resultados.csv'),('B4b','modelo_B4b_LHS/modelo_B4b_LHS_resultados.csv')]
cols=['#1f4e79','#4a90c2','#2a9d8f','#e9a23b','#d1495b','#6a040f']
fig,ax=plt.subplots(2,2,figsize=(7.0,4.4),sharex=True)
z=1.96; final={}
for (s,f),c in zip(sc,cols):
    x=pd.read_csv(base+f).iloc[:,2].values; n=np.arange(1,len(x)+1); sl=slice(9,None)
    m=np.cumsum(x)/n; v=(np.cumsum(x*x)-n*m*m)/np.maximum(n-1,1); sd=np.sqrt(np.clip(v,0,None))
    mn=np.minimum.accumulate(x); k=np.cumsum(x<1); p=k/n
    d=1+z*z/n; ce=(p+z*z/(2*n))/d; h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    ax[0,0].plot(n[sl],m[sl],color=c,lw=0.9,label=s); ax[0,1].plot(n[sl],sd[sl],color=c,lw=0.9)
    ax[1,0].plot(n[sl],mn[sl],color=c,lw=0.9)
    ax[1,1].fill_between(n[sl],100*(ce-h)[sl],100*(ce+h)[sl],color=c,alpha=0.10,lw=0)
    ax[1,1].plot(n[sl],100*p[sl],color=c,lw=1.0)
    final[s]=(100*p[-1],c)
for a in ax.flat:
    a.set_xscale('log'); a.set_xlim(10,1e4); a.grid(True,which='major',lw=0.3,alpha=0.5)
for a in (ax[0,0],ax[1,0]): a.axhline(1,color='k',ls='--',lw=0.6)
# etiquetas directas en (d)
ypos={'B4b':104,'B4a':95,'B3':76.1,'B2b':50.8,'B2a':7,'B1':-2}
for s,(pf,c) in final.items():
    txt=f'{s}: {pf:.1f} %' if 0<pf<100 else f'{s}: {pf:.0f} %'
    ax[1,1].annotate(txt,xy=(1e4,pf),xytext=(1.12e4,ypos[s]),textcoords='data',fontsize=7,color=c,va='center',
        annotation_clip=False,arrowprops=dict(arrowstyle='-',color=c,lw=0.5) if abs(ypos[s]-pf)>2 else None)
ax[1,1].set_ylim(-5,108)
ax[0,0].set_ylabel('Media de FS'); ax[0,1].set_ylabel('Desviación estándar de FS')
ax[1,0].set_ylabel('FS mínimo'); ax[1,1].set_ylabel(r'$\hat P_f$ (%)')
ax[1,0].set_xlabel(r'Número de simulaciones $n$'); ax[1,1].set_xlabel(r'Número de simulaciones $n$')
for a,t in zip(ax.flat,'abcd'): a.set_title(f'({t})',loc='left',fontsize=8,pad=2)
ax[0,0].legend(ncol=3,frameon=False,loc='center right',handlelength=1.2,columnspacing=0.8)
fig.tight_layout(pad=0.4,h_pad=0.6,w_pad=1.0); fig.subplots_adjust(right=0.90)
fig.savefig(FIG/'B_convergencia_4paneles.png',dpi=300)
print(final)
