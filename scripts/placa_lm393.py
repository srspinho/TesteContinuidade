import sys, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, Polygon, Arc
from matplotlib.lines import Line2D
W,H=20,15
o=1  # deslocamento de colunas
def P(c,r): return (c+o,r)

traces = {
 'V+':  [[(0,1),(18,1)],[(8,1),(8,5)],[(2,1),(2,5)],[(9,1),(9,3)],[(13,1),(13,9)]],
 'GND': [[(0,13),(18,13)],[(10,3),(10,5),(11,5),(11,13)],[(7,12),(7,13)]],
 'B':   [[(3,4),(3,7)]],
 'OUT': [[(7,7),(8,7),(8,8)]],
 'C':   [[(4,5),(4,9),(2,9),(2,10)],[(4,9),(5,9)]],
 'L':   [[(5,12),(6,12)]],
 'REF': [[(9,8),(9,12)]],
 'IN+': [[(10,8),(10,11)]],
 'RV2': [[(10,12),(11,12)]],
 'S':   [[(14,5),(14,10)],[(14,7),(18,7)],[(14,9),(18,9)]],
 'M':   [[(15,4),(15,5)],[(16,5),(17,5),(18,5)]],
}
traces={k:[[P(*p) for p in t] for t in v] for k,v in traces.items()}
netcol={'V+':'#d62728','GND':'#333333','B':'#2ca02c','OUT':'#17becf','C':'#1f77b4','L':'#9467bd',
        'REF':'#bcbd22','IN+':'#ff7f0e','RV2':'#bcbd22','S':'#e377c2','M':'#8c564b'}
pads={P(0,1):('+3 V (SW1)','#d62728'), P(0,13):('BAT −','#222'),
      P(18,5):('VU +','#8c564b'), P(18,7):('VU −','#e377c2'),
      P(18,9):('PONTA + (vermelha)','#e377c2'), P(18,13):('PONTA − (preta)','#222')}

def board(ax,mirror,title):
    X=(lambda c: W-1-c) if mirror else (lambda c:c); Y=lambda r:H-1-r
    ax.add_patch(FancyBboxPatch((-1.3,-0.8),W+1.6,H+0.9,boxstyle='round,pad=0,rounding_size=0.3',
                 fc='#d9b97a' if mirror else '#e9cf9a',ec='#8a6d3b',lw=2))
    for c in range(W):
        for r in range(H):
            ax.add_patch(Circle((X(c),Y(r)),0.30,fc='#c98b3a' if mirror else '#e9cf9a',ec='#9a6a2a',lw=1))
            ax.add_patch(Circle((X(c),Y(r)),0.12,fc='white',ec='none'))
    for c in range(W): ax.text(X(c),H-0.55,chr(65+c),ha='center',va='bottom',fontsize=8,color='#6b5228')
    for r in range(H): ax.text(-0.85 if not mirror else W-0.15,Y(r),str(r+1),ha='center',va='center',fontsize=8,color='#6b5228')
    ax.set_title(title,fontsize=14,pad=14); return X,Y

def seg(ax,X,Y,pts,**kw): ax.plot([X(p[0]) for p in pts],[Y(p[1]) for p in pts],solid_capstyle='round',**kw)
def pin(ax,X,Y,p): ax.add_patch(Circle((X(p[0]),Y(p[1])),0.13,fc='#555',zorder=8))

def resistor(ax,X,Y,a,b,label,bands,side=1):
    a,b=P(*a),P(*b)
    seg(ax,X,Y,[a,b],color='#9a9a9a',lw=2.5,zorder=3)
    x1,y1,x2,y2=X(a[0]),Y(a[1]),X(b[0]),Y(b[1]); mx,my=(x1+x2)/2,(y1+y2)/2; hz=abs(y1-y2)<1e-6
    w,h=(1.9,0.62) if hz else (0.62,1.9)
    ax.add_patch(FancyBboxPatch((mx-w/2,my-h/2),w,h,boxstyle='round,pad=0,rounding_size=0.25',fc='#e8d8b0',ec='#7a6a4a',lw=1.2,zorder=4))
    for i,bc in enumerate(bands):
        d=-0.55+i*0.33
        if hz: ax.add_patch(Rectangle((mx+d-0.07,my-h/2),0.14,h,fc=bc,ec='none',zorder=5))
        else: ax.add_patch(Rectangle((mx-w/2,my-d-0.07),w,0.14,fc=bc,ec='none',zorder=5))
    if hz: ax.text(mx,my+0.45*side,label,ha='center',va='bottom' if side>0 else 'top',fontsize=8.5,zorder=6,fontweight='bold')
    else: ax.text(mx+0.4*side,my,label,ha='left' if side>0 else 'right',va='center',fontsize=8.5,zorder=6,fontweight='bold')
    pin(ax,X,Y,a); pin(ax,X,Y,b)

def cap(ax,X,Y,a,b,label,dx=0,dy=0.55):
    a,b=P(*a),P(*b); mx,my=(X(a[0])+X(b[0]))/2,(Y(a[1])+Y(b[1]))/2
    ax.add_patch(FancyBboxPatch((mx-0.75,my-0.32),1.5,0.64,boxstyle='round,pad=0,rounding_size=0.3',fc='#f2c14e',ec='#a07a1a',zorder=7))
    ax.text(mx+dx,my+dy,label,ha='center',va='bottom',fontsize=8.5,fontweight='bold',zorder=9)
    pin(ax,X,Y,a); pin(ax,X,Y,b)

def trimpot(ax,X,Y,pins,label,wiper_idx=1):
    pins=[P(*p) for p in pins]; xs=[X(p[0]) for p in pins]; y=Y(pins[0][1])
    ax.add_patch(Rectangle((min(xs)-0.5,y-0.5),max(xs)-min(xs)+1,1,fc='#2a5bd7',ec='#123',zorder=7))
    wx=X(pins[wiper_idx][0])
    ax.add_patch(Circle((wx,y+0.05),0.33,fc='#ddd',ec='#555',zorder=8))
    ax.plot([wx-0.22,wx+0.22],[y+0.05,y+0.05],color='#333',lw=1.5,zorder=9)
    ax.text(wx,y-0.62,label,ha='center',va='top',fontsize=8.5,fontweight='bold',zorder=9)
    for p in pins: pin(ax,X,Y,p)

def components(ax,X,Y):
    BR,BK,RD,OR,YE,VI='#7b3f00','#111','#d00','#f80','#fd0','#8a2be2'
    resistor(ax,X,Y,(3,1),(3,4),'R9 10k',[BR,BK,OR],side=-1)
    resistor(ax,X,Y,(3,7),(7,7),'R8 2k2',[RD,RD,RD])
    resistor(ax,X,Y,(5,9),(5,12),'R5\n100',[BR,BK,BR])
    resistor(ax,X,Y,(9,9),(13,9),'R7 10k',[BR,BK,OR])
    resistor(ax,X,Y,(10,10),(14,10),'R6 10k',[BR,BK,OR],side=-1)
    resistor(ax,X,Y,(14,1),(14,5),'R1\n1k',[BR,BK,RD],side=-1)
    resistor(ax,X,Y,(15,1),(15,4),'R2\n4k7',[YE,VI,RD])
    cap(ax,X,Y,(9,3),(10,3),'C2 100n')
    cap(ax,X,Y,(10,11),(11,11),'C1',dx=-1.35,dy=-0.25)
    trimpot(ax,X,Y,[(9,12),(10,12),(11,12)],'RV2 500 Ω (limiar)')
    trimpot(ax,X,Y,[(15,5),(16,5),(17,5)],'RV1 22k (VU)')
    # LM393 DIP-8
    x0,x1=X(P(8,0)[0])-0.6,X(P(11,0)[0])+0.6; yt,yb=Y(5)+0.55,Y(8)-0.55
    ax.add_patch(Rectangle((x0,yb),x1-x0,yt-yb,fc='#1d1d1d',ec='#000',zorder=7))
    ax.add_patch(Arc((x0,(yt+yb)/2),0.9,0.9,theta1=-90,theta2=90,color='#888',lw=1.5,zorder=8))
    ax.text((x0+x1)/2,(yt+yb)/2,'U1\nLM393',color='white',ha='center',va='center',fontsize=9,fontweight='bold',zorder=9)
    for i,c in enumerate(range(8,12)):
        pin(ax,X,Y,P(c,8)); ax.text(X(P(c,8)[0]),Y(8)-0.42,str(i+1),ha='center',va='top',fontsize=7,color='white',zorder=9)
        pin(ax,X,Y,P(c,5)); ax.text(X(P(c,5)[0]),Y(5)+0.42,str(8-i),ha='center',va='bottom',fontsize=7,color='white',zorder=9)
    ax.add_patch(Circle((x0+0.3,yb+0.3),0.12,fc='#888',zorder=9))
    # Q1 BC557 TO-92: E B C da esquerda p/ direita, face plana p/ CIMA
    q=[P(2,5),P(3,5),P(4,5)]; xa,xb=X(q[0][0])-0.45,X(q[2][0])+0.45; yf=Y(5)+0.4; yc=Y(5)-0.7
    ax.add_patch(Polygon([(xa,yf),(xb,yf),(xb,yc+0.2),(X(q[1][0]),yc-0.15),(xa,yc+0.2)],closed=True,fc='#222',ec='#000',zorder=7))
    ax.text(X(q[1][0]),Y(5)-0.25,'Q1 BC557',color='white',ha='center',va='center',fontsize=7,fontweight='bold',zorder=9)
    for p,l in zip(q,'EBC'):
        pin(ax,X,Y,p); ax.text(X(p[0]),Y(5)+0.5,l,ha='center',va='bottom',fontsize=8,fontweight='bold',zorder=9)
    ax.text(X(q[1][0]),Y(5)-1.2,'face plana p/ cima',ha='center',va='top',fontsize=7,zorder=9)
    # buzzer
    bz=P(2,11.5)
    ax.add_patch(Circle((X(bz[0]),Y(bz[1])),2.35,fc='#1a1a1a',ec='#000',zorder=7,alpha=0.92))
    ax.add_patch(Circle((X(bz[0]),Y(bz[1])),0.35,fc='#444',ec='#777',zorder=8))
    ax.text(X(bz[0])+1.05,Y(bz[1]),'BZ1',color='white',ha='center',va='center',fontsize=10,fontweight='bold',zorder=9)
    ax.text(X(bz[0])+0.6,Y(10)-0.5,'+',color='#ff5050',ha='center',va='center',fontsize=14,fontweight='bold',zorder=9)
    pin(ax,X,Y,P(2,10)); pin(ax,X,Y,P(2,13))
    # LED A (6,12) K (7,12)
    cx,cy=(X(P(6,0)[0])+X(P(7,0)[0]))/2,Y(12)
    ax.add_patch(Circle((cx,cy),0.75,fc='#ff4040',ec='#900',zorder=7,alpha=0.9))
    ax.plot([cx+0.45,cx+0.45],[cy-0.75,cy+0.75],color='#900',lw=2,zorder=8)
    ax.text(cx,cy+0.85,'LED1',ha='center',va='bottom',fontsize=8,fontweight='bold',zorder=9)
    pin(ax,X,Y,P(6,12)); pin(ax,X,Y,P(7,12))

def wires_out(ax,X,Y):
    for (c,r),(lab,col) in pads.items():
        x,y=X(c),Y(r); left=x<W/2; dx=-1.9 if left else 1.9
        ax.plot([x,x+dx],[y,y],color=col,lw=3,zorder=9,solid_capstyle='round')
        ax.text(x+dx*1.08,y,lab,ha='right' if left else 'left',va='center',fontsize=9,fontweight='bold',color=col if col!='#222' else '#000')
        ax.add_patch(Circle((x,y),0.16,fc=col,zorder=10))

fig,axs=plt.subplots(1,2,figsize=(24,10.5))
X,Y=board(axs[0],False,'Lado dos componentes (vista de cima)')
for n,ts in traces.items():
    for t in ts: seg(axs[0],X,Y,t,color=netcol[n],lw=5,alpha=0.22,zorder=2)
components(axs[0],X,Y); wires_out(axs[0],X,Y)
X2,Y2=board(axs[1],True,'Lado da solda (vista de baixo — espelhada)')
for n,ts in traces.items():
    for t in ts:
        seg(axs[1],X2,Y2,t,color='#b8b8b8',lw=7,zorder=3); seg(axs[1],X2,Y2,t,color=netcol[n],lw=3,zorder=4)
allpins=[(3,1),(3,4),(3,7),(7,7),(5,9),(5,12),(9,9),(13,9),(10,10),(14,10),(14,1),(14,5),(15,1),(15,4),
         (9,3),(10,3),(10,11),(11,11),(9,12),(10,12),(11,12),(15,5),(16,5),(17,5),(2,5),(3,5),(4,5),
         (2,10),(2,13),(6,12),(7,12)]+[(c,5) for c in range(8,12)]+[(c,8) for c in range(8,12)]
for p in [P(*q) for q in allpins]+list(pads): axs[1].add_patch(Circle((X2(p[0]),Y2(p[1])),0.27,fc='#c0c0c0',ec='#666',zorder=5))
for (c,r),(lab,col) in pads.items():
    axs[1].text(X2(c),Y2(r)+0.42,lab.split(' (')[0],ha='center',va='bottom',fontsize=7.5,fontweight='bold',zorder=6,bbox=dict(fc='white',ec='none',alpha=0.75,pad=0.5))
for ax in axs: ax.set_xlim(-6.2,W+5.4); ax.set_ylim(-1.6,H+0.8); ax.set_aspect('equal'); ax.axis('off')
leg=[('V+ (3 V)','V+'),('GND','GND'),('Nó S (ponta +)','S'),('Entrada + (pino 3)','IN+'),('Referência (pino 2)','REF'),
     ('Saída (pino 1)','OUT'),('Base Q1','B'),('Coletor Q1','C'),('R5→LED','L'),('R2→RV1→VU +','M')]
fig.legend([Line2D([0],[0],color=netcol[k],lw=4) for _,k in leg],[l for l,_ in leg],loc='lower center',ncol=10,fontsize=10,frameon=False,bbox_to_anchor=(0.5,0.02))
fig.text(0.5,0.955,'Testador de continuidade com LM393 — placa perfurada (20 × 15 furos, passo 2,54 mm)',ha='center',fontsize=16,fontweight='bold')
fig.text(0.5,0.085,'Trilhas = fio nu / ponte de solda pelo lado de baixo.  D1 e D2 (1N4148, antiparalelo) soldados direto nos terminais do VU-meter.  '
         'SW1 fica entre o + das pilhas e o furo "+3 V".  Use soquete para o LM393.',ha='center',fontsize=10.5,style='italic')
plt.subplots_adjust(left=0.01,right=0.99,top=0.92,bottom=0.11,wspace=0.04)
fig.savefig(sys.argv[1],dpi=110)
