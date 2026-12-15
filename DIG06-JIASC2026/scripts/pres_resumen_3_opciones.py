import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RES = str(ROOT / "resultados") + "/"
FIG = ROOT / "figuras"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif'],'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':0.6})
r=pd.read_csv(RES+'resumen_corridas.csv'); r=r[r.metodo_EL=='Bishop'].set_index('corrida')
col={'A1':'#8B1E1E','A2':'#8B1E1E','B1':'#1f4e79','B1 (N=10^6)':'#1f4e79','B1rho':'#1f4e79','B2a':'#4a90c2','B2b':'#2a9d8f','RLEM iso':'#2a9d8f','RLEM aniso':'#2a9d8f','RLEM iso N=100':'#2a9d8f','B3':'#e9a23b','B4a':'#d1495b','B4b':'#d1495b'}
lab={'B1 (N=10^6)':'B1','B1rho':r'B1$\rho$','RLEM iso':'RLEM iso','RLEM aniso':'RLEM aniso','A1':'A'}
FSd={'A1':1.494,'B1 (N=10^6)':1.515,'B2a':1.215,'B2b':1.001,'B3':0.932,'B4a':0.734,'B4b':0.595}
# ---- (a) Pf vs FS determinista
fig,ax=plt.subplots(figsize=(6,4))
off={'A1':(8,4),'B1 (N=10^6)':(8,-3),'B2a':(8,-3),'B2b':(-38,6),'B3':(8,-3),'B4a':(8,-10),'B4b':(8,-3)}
for k,fs in FSd.items():
    p,lo,hi=r.loc[k,['Pf_pct','IC_lo_pct','IC_hi_pct']]
    ax.errorbar(fs,p,yerr=[[p-lo],[hi-p]],fmt='o',color=col[k],ms=7,capsize=2,lw=1)
    ax.annotate(lab.get(k,k),(fs,p),textcoords='offset points',xytext=off[k],fontsize=9,color=col[k])
ax.set_yscale('log'); ax.set_ylim(3e-4,200); ax.invert_xaxis()
ax.axvline(1,color='0.5',ls=':',lw=0.8); ax.text(0.99,4e-4,'FS = 1',color='0.4',fontsize=8)
ax.annotate('',xy=(1.494,30),xytext=(1.515,0.0015),arrowprops=dict(arrowstyle='<->',color='0.4',lw=0.8))
ax.text(1.47,0.15,'mismo FS ≈ 1.5,\n$P_f$ ×27 000',fontsize=8,color='0.3',ha='left')
ax.set_xlabel('FS determinista (Bishop, valores medios)'); ax.set_ylabel(r'$\hat P_f$ (%)  [IC Wilson 95 %]')
ax.set_title('(a) El FS determinista no ordena el riesgo',loc='left',fontsize=10)
fig.tight_layout(); fig.savefig(FIG/'opcion_a_Pf_vs_FS.png',dpi=220)
# ---- (b) N_req vs N usado
order=['B1 (N=10^6)','B1rho','B2a','A1','B2b','RLEM iso','RLEM aniso','B3','B4a']
fig,ax=plt.subplots(figsize=(6,4))
for i,k in enumerate(order[::-1]):
    nr=max(r.loc[k,'N_req_10pct'],1); nu=r.loc[k,'N']; ok=nu>=nr and r.loc[k,'fallas']>0
    ax.barh(i,nr,color=col[k],alpha=0.85,height=0.6)
    ax.plot(nu,i,'|',color='k',ms=16,mew=2)
    ax.text(max(nr,nu)*1.6,i,('✓' if ok else '✗')+f'  usado {nu:,.0f}'.replace(',',' '),va='center',fontsize=8,family='DejaVu Sans',color='#2e7d32' if ok else '#b03a2e')
ax.set_yticks(range(len(order))); ax.set_yticklabels([lab.get(k,k)+(' (cota)' if k=='B1rho' else '') for k in order[::-1]])
ax.set_xscale('log'); ax.set_xlim(0.5,3e9); ax.set_xlabel(r'Simulaciones necesarias para COV$(\hat P_f)$ = 10 %')
ax.set_title('(b) ¿Cuántas simulaciones bastan? Barra: necesarias; | : usadas',loc='left',fontsize=10)
fig.tight_layout(); fig.savefig(FIG/'opcion_b_Nreq.png',dpi=220)
# ---- (c) tabla-gráfica
rows=[('A (LHS)','A1'),('A (MC)','A2'),('B1','B1'),('B1 · 10⁶','B1 (N=10^6)'),('B1ρ','B1rho'),('B2a','B2a'),('B2b','B2b'),('B3','B3'),('B4a','B4a'),('B4b','B4b'),('RLEM iso','RLEM iso'),('RLEM aniso','RLEM aniso')]
def fmt(p):
    if p==0: return '0'
    if p<0.01: return f'{p:.4f}'
    if p>99: return f'{p:.2f}'.rstrip('0').rstrip('.')
    return f'{p:.2f}' if p<10 else f'{p:.1f}'
sup=str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')
def nfmt(nr,k0):
    if k0: return '> 2.6·10⁵'
    if nr<1: return '< 1'
    if nr>=1e5: e=int(np.floor(np.log10(nr)+0.01)); m=nr/10**e; return ('~10' if round(m)==1 else f'~{m:.0f}·10')+str(e).translate(sup)
    return f'~{nr:,.0f}'.replace(',',' ')
cells=[]
for nm,k in rows:
    x=r.loc[k]
    cov='—' if np.isnan(x.COV_pct) else (f'{x.COV_pct:.2f} %' if x.COV_pct<0.1 else f'{x.COV_pct:.1f} %')
    cells.append([nm,f'{int(x.N):,}'.replace(',',' '),f'{int(x.fallas):,}'.replace(',',' '),fmt(x.Pf_pct)+' %',f'[{fmt(x.IC_lo_pct)}, {fmt(x.IC_hi_pct)}]',
                  cov,f'{x.FS_media:.3f} ± {x.FS_sd:.3f}',nfmt(x.N_req_10pct,x.fallas==0),f'{x.us_por_sim:,.0f}'.replace(',',' ')])
hdr=['Corrida','N','Fallas','P̂f','IC 95 %','COV','FS media ± σ','N req','µs/sim']
fig,ax=plt.subplots(figsize=(9,4.2)); ax.axis('off')
t=ax.table(cellText=cells,colLabels=hdr,loc='center',cellLoc='center',colLoc='center')
t.auto_set_font_size(False); t.set_fontsize(8.5); t.auto_set_column_width(list(range(9))); t.scale(1,1.45)
for (i,j),c in t.get_celld().items():
    c.set_edgecolor('#dddddd'); c.set_linewidth(0.5)
    if i==0: c.set_text_props(weight='bold'); c.set_facecolor('#f0f0f0')
    elif j==0: c.get_text().set_color(col[rows[i-1][1]]); c.set_text_props(weight='bold')
    if i>0 and rows[i-1][1]=='B1 (N=10^6)': c.set_facecolor('#eef4fb')
ax.set_title('(c) Resumen de las corridas (Bishop)',loc='left',fontsize=10)
fig.tight_layout(); fig.savefig(FIG/'opcion_c_tabla.png',dpi=220)
