import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RES = str(ROOT / "resultados") + "/"
FIG = ROOT / "figuras"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif'],'font.size':10})
L=28; ang=np.radians(32); k=0.75
def P(x,y,z): return x+z*k*np.cos(ang), y+z*k*np.sin(ang)
sec=[(0,0),(60,0),(60,10),(40,10),(20,20),(0,20)]
def ground(x): return 20 if x<=20 else (20-(x-20)/2 if x<=40 else 10)
def circle(xe,xs,ymin):
    ye,ys=ground(xe),ground(xs)
    # center (xc,yc) equidistant from entry/exit, R=yc-ymin
    best=None
    for xc in np.linspace(xe,xs,4001):
        # from |c-e|=|c-s|: solve yc linearly
        # (xc-xe)^2+(yc-ye)^2=(xc-xs)^2+(yc-ys)^2
        yc=((xc-xs)**2-(xc-xe)**2+ys**2-ye**2)/(2*(ys-ye))
        R=np.hypot(xc-xe,yc-ye); err=abs(yc-R-ymin)
        if best is None or err<best[0]: best=(err,xc,yc,R)
    _,xc,yc,R=best
    a1=np.arctan2(ye-yc,xe-xc); a2=np.arctan2(ys-yc,xs-xc)
    t=np.linspace(a1,a2+2*np.pi if a2<a1 else a2,200) if False else np.linspace(a1,a2,200)
    if np.cos(a1)>np.cos(a2): pass
    th=np.linspace(min(a1,a2),max(a1,a2),300)
    pts=np.c_[xc+R*np.cos(th),yc+R*np.sin(th)]
    pts=pts[pts[:,1]<=np.array([ground(x)+1e-6 for x in pts[:,0]])]
    return pts[np.argsort(pts[:,0])]
def block(ax,fill_mass=None,wt=False,title=''):
    cy='#1aa3b3'
    F=[P(x,y,0) for x,y in sec]; B=[P(x,y,L) for x,y in sec]
    # top surfaces (visible): crest, slope, ground right
    for (x1,y1),(x2,y2) in [((0,20),(20,20)),((20,20),(40,10)),((40,10),(60,10))]:
        ax.add_patch(Polygon([P(x1,y1,0),P(x2,y2,0),P(x2,y2,L),P(x1,y1,L)],closed=True,fc='#f4efe4',ec=cy,lw=1.2))
    ax.add_patch(Polygon([P(60,0,0),P(60,0,L),P(60,10,L),P(60,10,0)],closed=True,fc='#e9e2d2',ec=cy,lw=1.2))
    ax.add_patch(Polygon(F,closed=True,fc='#fbf8f1',ec=cy,lw=1.4))
    ax.set_title(title,fontsize=10.5,loc='left')
def surface(ax,pts,mass=True,lw=1.6,color='k',alpha=1):
    xs,ys=pts[:,0],pts[:,1]
    if mass:
        top=[(x,ground(x)) for x in np.linspace(xs[0],xs[-1],50)]
        poly=[P(x,y,0) for x,y in list(zip(xs,ys))+top[::-1]]
        ax.add_patch(Polygon(poly,closed=True,fc='#e8a07a',alpha=0.45,ec='none'))
    X,Y=zip(*[P(x,y,0) for x,y in pts]); ax.plot(X,Y,color=color,lw=lw,alpha=alpha)
    for x,y in [pts[0],pts[-1]]:
        a=P(x,y,0); b=P(x,y,L); ax.plot([a[0],b[0]],[a[1],b[1]],color=color,lw=lw*0.8,alpha=alpha)
fig,axs=plt.subplots(1,3,figsize=(13,3.2))
# (a) Modelo A: circulo profundo
ax=axs[0]; block(ax,title='(a) Modelo A ($\\phi=0$): círculo profundo')
surface(ax,circle(3,47,1.5))
# (b) Modelo B: circulo de pie, con NF en B3-B4
ax=axs[1]; block(ax,title='(b) Modelo B ($c\'$–$\\phi\'$): círculo de pie')
surface(ax,circle(18,41,9.3))
wt=[(0,19),(20,18),(40,10),(60,10)]
X,Y=zip(*[P(x,y,0) for x,y in wt]); ax.plot(X,Y,color='#1f6fd1',lw=1.3,ls='--')
a=P(5,19,0); ax.annotate('NF (B3, B4)',xy=a,xytext=(a[0]+1,a[1]-6),fontsize=8.5,color='#1f6fd1',arrowprops=dict(arrowstyle='-',color='#1f6fd1',lw=0.7))
for kh_y in (14,17):
    a=P(30,kh_y,0); ax.annotate('',xy=(a[0]+6,a[1]),xytext=a,arrowprops=dict(arrowstyle='->',color='#8B1E1E',lw=1.2))
ax.text(P(36,17,0)[0]+1,P(36,17,0)[1]+1,'$k_h W$ (B2, B4)',fontsize=8.5,color='#8B1E1E')
# (c) RLEM: superficie distinta en cada simulacion
ax=axs[2]; block(ax,title='(c) RLEM: una superficie por simulación')
clipF=Polygon([P(x,y,0) for x,y in sec],closed=True,transform=ax.transData)
rng=np.random.default_rng(3)
fx=np.linspace(0,60,61); fy=np.linspace(0,20,21)
G=rng.normal(size=(21,61)); from scipy.ndimage import gaussian_filter; G=gaussian_filter(G,3)
for i in range(20):
    for j in range(60):
        xm,ym=fx[j]+0.5,fy[i]+0.5
        if ym<ground(xm)+1:
            v=G[i,j]/G.std(); c=plt.cm.YlOrBr(0.35+0.18*v)
            pp=ax.add_patch(Polygon([P(fx[j],fy[i],0),P(fx[j+1],fy[i],0),P(fx[j+1],fy[i+1],0),P(fx[j],fy[i+1],0)],fc=c,ec='none',alpha=0.55)); pp.set_clip_path(clipF)
for xe,xs,ym in [(12,44,6),(16,42,8.5),(20,40.5,9.6),(9,46,4)]:
    surface(ax,circle(xe,xs,ym),mass=False,lw=0.9,color='0.25',alpha=0.8)
surface(ax,circle(17,42.5,8),mass=False,lw=1.8)
for ax in axs: ax.set_aspect('equal'); ax.axis('off'); ax.autoscale_view(); ax.set_xlim(-2,80); ax.set_ylim(-1,33)
fig.text(0.5,0.01,'Esquema: el análisis 2D supone una superficie cilíndrica de largo infinito (deformación plana).',ha='center',fontsize=9,color='0.35')
fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig(FIG/'falla_3D_modelos.png',dpi=220,bbox_inches='tight',pad_inches=0.1)
