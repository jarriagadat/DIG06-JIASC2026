import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RES = str(ROOT / "resultados") + "/"
FIG = ROOT / "figuras"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif'],'font.size':7,'axes.labelsize':7,
 'xtick.labelsize':6,'ytick.labelsize':6,'legend.fontsize':6,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':0.5})
base=RES
d=pd.read_csv(base+'figuras_MC_LHS/replicas_MC_LHS.csv')
info=[('A',r'A ($\phi=0$, 1 variable)','#8B1E1E'),('B2a',r'B2a ($k_h=0.1$)','#4a90c2'),
      ('B2b',r'B2b ($k_h=0.2$)','#2a9d8f'),('B3',r'B3 (nivel freático alto)','#e9a23b')]
fig,axs=plt.subplots(2,2,figsize=(3.5,3.2))
for a,(m,lab,c) in zip(axs.flat,info):
    g=d[d.modelo==m]; mc=g[g.metodo=='MC'].sort_values('N'); lh=g[g.metodo=='LHS'].sort_values('N')
    a.plot(mc.N,100*mc.sd_MC_teorico,'k--',lw=0.6,label='MC teórico')
    a.plot(mc.N,100*mc.sd,'o-',color=c,mfc='white',ms=3,lw=0.9,label='MC (réplicas)')
    a.plot(lh.N,100*lh.sd,'s-',color=c,ms=3,lw=0.9,label='LHS (réplicas)')
    a.set_xscale('log'); a.set_yscale('log'); a.grid(True,which='major',lw=0.3,alpha=0.5)
    pf={'A':26.951,'B2a':3.19,'B2b':50.81,'B3':76.08}[m]
    a.set_title(lab+'\n'+r'$P_f$ = '+f'{pf:.1f} %',fontsize=6.5,pad=2)
    a.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    a.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_: f'{v:g}'))
    a.yaxis.set_major_locator(matplotlib.ticker.LogLocator(base=10,subs=(1,2,5)))
for a in axs[1]: a.set_xlabel(r'$N$')
for a in axs[:,0]: a.set_ylabel(r'Desv. est. de $\hat P_f$ (pp)')
from matplotlib.lines import Line2D
h=[Line2D([],[],color='k',ls='--',lw=0.6),Line2D([],[],color='0.35',marker='o',mfc='white',ms=3,lw=0.9),Line2D([],[],color='0.35',marker='s',ms=3,lw=0.9)]
l=['MC teórico','MC (réplicas)','LHS (réplicas)']
fig.legend(h,l,loc='upper center',ncol=3,frameon=False,bbox_to_anchor=(0.5,1.0))
fig.tight_layout(pad=0.3,h_pad=0.6,w_pad=0.6,rect=(0,0,1,0.94)); fig.savefig(FIG/'MC_vs_LHS_dispersion3.png',dpi=300)

# ---- N requerido
fig,ax=plt.subplots(figsize=(3.5,2.3))
p=np.logspace(-5.4,np.log10(0.9995),400)
for dl,ls,lab in [(0.10,'-','MC teórico, COV = 10 %'),(0.05,'--','MC teórico, COV = 5 %')]:
    ax.plot(100*p,(1-p)/(dl**2*p),'k',ls=ls,lw=0.8,label=lab)
ax.axhline(1e4,color='#b03a2e',ls=':',lw=0.8); ax.text(1.2e-3,1.25e4,r'$N$ usado = 10 000',color='#b03a2e',fontsize=6)
pts=[('B1$\\rho$ (0 fallas en $10^4$: cota)',0.00038,'#1f4e79','v',(8,6)),('B1 ($N=10^6$)',1e-5,'#1f4e79','o',(-4,-20)),('B2a ($k_h=0.1$)',0.0319,'#4a90c2','o',(-30,-14)),
     ('B2b ($k_h=0.2$)',0.5081,'#2a9d8f','o',(-75,-3)),('B3',0.7608,'#e9a23b','o',(-18,-12)),('B4a (B4b: 100 %)',0.9988,'#d1495b','o',(-85,-3))]
pts.append(('A',0.26951,'#8B1E1E','o',(-10,6)))
for lab,pf,c,mk,off in pts:
    n=(1-pf)/(0.01*pf); ax.plot(100*pf,n,mk,color=c,ms=5)
    ax.annotate(lab,(100*pf,n),textcoords='offset points',xytext=off,fontsize=6,color=c)
for pf in (0.547,0.595):
    ax.plot(100*pf,(1-pf)/(0.01*pf),'D',mfc='white',mec='#2a9d8f',ms=4,mew=0.9)
ax.annotate('B2b RLEM\n(iso. y aniso.)',(100*0.57,(1-0.57)/(0.01*0.57)),textcoords='offset points',xytext=(8,8),fontsize=6,color='#2a9d8f')
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(5e-4,180); ax.set_ylim(5e-2,3e8)
ax.set_xlabel(r'$P_f$ (%)'); ax.set_ylabel(r'$N$ necesario'); ax.grid(True,which='major',lw=0.3,alpha=0.5)
ax.legend(frameon=False,loc='lower left')
fig.tight_layout(pad=0.3); fig.savefig(FIG/'B_N_requerido3.png',dpi=300)
