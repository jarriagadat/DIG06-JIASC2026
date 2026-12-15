import pandas as pd, numpy as np, re, glob, os
from scipy.stats import norm
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RES = str(ROOT / "resultados") + "/"
FIG = ROOT / "figuras"
FIG.mkdir(exist_ok=True)
base=RES
runs=[('A1','modelo_A1','LHS'),('A2','modelo_A2','MC'),('B1','modelo_B1_LHS','LHS'),('B1 (N=10^6)','modelo_B1_LHS_N1M','LHS'),
      ('B1rho','modelo_B1rho_LHS','LHS'),('B2a','modelo_B2a_LHS','LHS'),('B2b','modelo_B2b_LHS','LHS'),('B3','modelo_B3_LHS','LHS'),
      ('B4a','modelo_B4a_LHS','LHS'),('B4b','modelo_B4b_LHS','LHS'),('RLEM iso N=100','modelo_B2b_RLEM_N100','LHS'),
      ('RLEM iso','modelo_B2b_RLEM_N1000','LHS'),('RLEM aniso','modelo_B2b_RLEM_N1000_aniso','LHS')]
def wil(k,n,z=1.96):
    p=k/n; c=(p+z*z/(2*n))/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n); return max(c-h,0),min(c+h,1)
rows=[]
for metodo in ['Bishop','Morgenstern-Price']:
  for name,d,m in runs:
      csv=[f for f in glob.glob(base+d+'/*.csv')][0]
      df=pd.read_csv(csv); cB=[c for c in df.columns if 'bishop' in c][0]; cG=[c for c in df.columns if 'gle' in c][0]
      fsB,fsG=(df[cB].values,df[cG].values) if metodo=='Bishop' else (df[cG].values,df[cB].values)
      N=len(fsB); k=int((fsB<1).sum()); kG=int((fsG<1).sum()); p=k/N; lo,hi=wil(k,N)
      mu,s=fsB.mean(),fsB.std(ddof=1); V=s/mu; bN=(mu-1)/s; bLN=np.log(mu/np.sqrt(1+V**2))/np.sqrt(np.log(1+V**2))
      pp=p if k>0 else hi
      nreq=(1-pp)/(0.01*pp) if pp<1 else 0
      log=open(glob.glob(base+d+'/*.enginelog')[0]).read()
      ts=float(re.search(r'surface search: ([\d.]+)',log).group(1)); tp=float(re.search(r'statistics: ([\d.]+)',log).group(1)); tt=float(re.search(r'Total time: ([\d.]+)',log).group(1))
      rows.append(dict(corrida=name,metodo_EL=metodo,muestreo=m,N=N,fallas=k,fallas_otro_metodo=kG,Pf_pct=100*p,IC_lo_pct=100*lo,IC_hi_pct=100*hi,
          COV_pct=100*np.sqrt((1-p)/(N*p)) if 0<k<N else np.nan,FS_media=mu,FS_sd=s,FS_min=fsB.min(),beta_N=bN,Pf_betaN_pct=100*norm.cdf(-bN),
          beta_LN=bLN,Pf_betaLN_pct=100*norm.cdf(-bLN),N_req_10pct=nreq,cota=(k==0),t_superficie_s=ts,t_prob_s=tp,t_total_s=tt,us_por_sim=1e6*tp/N))
r=pd.DataFrame(rows); r['nota']=''
r.loc[(r.corrida=='A2')&(r.metodo_EL!='Bishop'),'nota']='1 simulacion GLE no convergio (FS=-108; Bishop=2.44) y cuenta como falla'
r.to_csv(RES+'resumen_corridas.csv',index=False,float_format='%.6g')
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
print(r.drop(columns=['cota']).to_string(float_format=lambda v:f'{v:.4g}'))
