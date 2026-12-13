import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, Polygon
import sys
W,H=10,9   # furos: colunas 0..15, linhas 0..13

# ---------- netlist geométrica ----------
# trilhas/jumpers do lado da solda: listas de pontos (col,lin)
traces = {
 'V+':  [[(0,0),(9,0)],[(3,0),(3,1)]],
 'GND': [[(0,8),(9,8)],[(8,6),(8,8)]],
 'C':   [[(6,6),(6,7),(5,7)]],
 'L':   [[(7,1),(8,1)]],
 'B':   [[(7,5),(7,7)]],
 'P':   [[(0,5),(3,5)],[(2,4),(2,5)]],
 'X':   [[(6,4),(6,3)]],
 'M':   [[(7,3),(9,3)]],
}
netcol={'V+':'#d62728','GND':'#333333','C':'#1f77b4','L':'#9467bd','B':'#2ca02c',
        'P':'#ff7f0e','X':'#8c564b','M':'#e377c2'}
pads = {
 (0,0):('BAT + (via chave)','#d62728'), (1,0):('PONTA + ','#d62728'), (2,0):('BUZZER +','#d62728'),
 (8,1):('LED ânodo','#9467bd'), (9,3):('VU +','#e377c2'), (0,5):('PONTA −','#ff7f0e'),
 (5,7):('BUZZER −','#1f77b4'), (6,7):('LED cátodo','#1f77b4'),
 (0,8):('BAT −','#222'), (1,8):('VU −','#222'),
}

curto={(0,0):'BAT+',(1,0):'P+',(2,0):'BZ+',(8,1):'LED A',(9,3):'VU+',(0,5):'P−',(5,7):'BZ−',(6,7):'LED K',(0,8):'BAT−',(1,8):'VU−'}
def board(ax, mirror=False, title=''):
    X=(lambda c: W-1-c) if mirror else (lambda c: c)
    Y=lambda r: H-1-r
    ax.add_patch(FancyBboxPatch((-1.3,-0.8),W+1.6,H+0.9,boxstyle='round,pad=0,rounding_size=0.3',
                 fc='#e9cf9a' if not mirror else '#d9b97a',ec='#8a6d3b',lw=2))
    for c in range(W):
        for r in range(H):
            ax.add_patch(Circle((X(c),Y(r)),0.30,fc='#c98b3a' if mirror else '#e9cf9a',ec='#9a6a2a',lw=1))
            ax.add_patch(Circle((X(c),Y(r)),0.12,fc='white',ec='none'))
    # coordenadas
    for c in range(W):
        ax.text(X(c),H-0.55,chr(65+c),ha='center',va='bottom',fontsize=8,color='#6b5228')
    for r in range(H):
        ax.text(-0.85 if not mirror else W-0.15,Y(r),str(r+1),ha='center',va='center',fontsize=8,color='#6b5228')
    ax.set_title(title,fontsize=14,pad=14)
    return X,Y

def seg(ax,X,Y,pts,**kw):
    ax.plot([X(p[0]) for p in pts],[Y(p[1]) for p in pts],solid_capstyle='round',**kw)

def resistor(ax,X,Y,a,b,label,bands):
    seg(ax,X,Y,[a,b],color='#9a9a9a',lw=2.5,zorder=3)
    (x1,y1),(x2,y2)=(X(a[0]),Y(a[1])),(X(b[0]),Y(b[1]))
    mx,my=(x1+x2)/2,(y1+y2)/2; horiz=abs(y1-y2)<1e-6
    w,h=(1.9,0.62) if horiz else (0.62,1.9)
    ax.add_patch(FancyBboxPatch((mx-w/2,my-h/2),w,h,boxstyle='round,pad=0,rounding_size=0.25',fc='#e8d8b0',ec='#7a6a4a',lw=1.2,zorder=4))
    for i,bc in enumerate(bands):
        o=-0.55+i*0.33
        if horiz: ax.add_patch(Rectangle((mx+o-0.07,my-h/2),0.14,h,fc=bc,ec='none',zorder=5))
        else:     ax.add_patch(Rectangle((mx-w/2,my-o-0.07),w,0.14,fc=bc,ec='none',zorder=5))
    if horiz: ax.text(mx,my+0.55,label,ha='center',va='bottom',fontsize=9,zorder=6,fontweight='bold')
    else: ax.text(mx+0.45,my,label,ha='left',va='center',fontsize=9,zorder=6,fontweight='bold')
    for p in (a,b): ax.add_patch(Circle((X(p[0]),Y(p[1])),0.13,fc='#555',zorder=6))

def pin(ax,X,Y,p): ax.add_patch(Circle((X(p[0]),Y(p[1])),0.13,fc='#555',zorder=8))

def components(ax,X,Y):
    BR,BK,RD,OR,YE,VI='#7b3f00','#111','#d00','#f80','#fd0','#8a2be2'
    resistor(ax,X,Y,(3,1),(7,1),'R5 100',[BR,BK,BR])
    resistor(ax,X,Y,(2,4),(6,4),'R2 4k7',[YE,VI,RD])
    resistor(ax,X,Y,(3,5),(7,5),'R3 1k',[BR,BK,RD])
    # R4 em pé (H8–H9)
    cx,cy=X(7),Y(7.5)
    ax.add_patch(Circle((cx,cy+0.5),0.5,fc='#e8d8b0',ec='#7a6a4a',zorder=6))
    ax.plot([cx,cx],[Y(7),Y(8)],color='#9a9a9a',lw=2.5,zorder=5)
    ax.text(X(8)+0.55,Y(7.8),'R4 470\n(em pé)',ha='left',va='center',fontsize=8,fontweight='bold',zorder=9)
    pin(ax,X,Y,(7,7)); pin(ax,X,Y,(7,8))
    # trimpot RV1 G4 H4 I4
    ax.add_patch(Rectangle((X(6)-0.5,Y(3)-0.5),X(8)-X(6)+1.0,1.0,fc='#2a5bd7',ec='#123',zorder=7))
    ax.add_patch(Circle((X(7),Y(3)+0.05),0.33,fc='#ddd',ec='#555',zorder=8))
    ax.plot([X(7)-0.22,X(7)+0.22],[Y(3)+0.05,Y(3)+0.05],color='#333',lw=1.5,zorder=9)
    ax.text(X(7),Y(3)+0.62,'RV1 22k',ha='center',va='bottom',fontsize=8.5,fontweight='bold',zorder=9)
    for c in (6,7,8): pin(ax,X,Y,(c,3))
    # Q1 TO-92: C G7, B H7, E I7, face plana p/ baixo
    xs=[X(6),X(8)]; x0,x1=min(xs)-0.45,max(xs)+0.45; yt=Y(6)+0.7; yb=Y(6)-0.35
    ax.add_patch(Polygon([(x0,yb),(x1,yb),(x1,yt-0.2),(X(7),yt+0.15),(x0,yt-0.2)],closed=True,fc='#222',ec='#000',zorder=7))
    ax.text(X(7),Y(6)+0.35,'Q1 BC547',color='white',ha='center',va='center',fontsize=7,fontweight='bold',zorder=9)
    for c,l in ((6,'C'),(7,'B'),(8,'E')):
        pin(ax,X,Y,(c,6)); ax.text(X(c),Y(6)-0.45,l,ha='center',va='top',fontsize=7,fontweight='bold',color='white',zorder=9,
                                    bbox=dict(fc='#222',ec='none',pad=0.5))

def wires_out(ax,X,Y,mirror=False):
    for (c,r),(lab,col) in pads.items():
        x,y=X(c),Y(r)
        if r<=1 and c not in (0,9): dx,dy,ha,va=0,1.4+0.0*(r),'center','bottom'
        elif r==0: dx,dy,ha,va=0,1.4,'center','bottom'
        elif c==0: dx,dy,ha,va=-1.6,0,'right','center'
        elif c==9: dx,dy,ha,va=1.6,0,'left','center'
        else: dx,dy,ha,va=0,-1.9,'center','top'
        ax.plot([x,x+dx],[y,y+dy],color=col,lw=3,zorder=9,solid_capstyle='round')
        tx,ty=x+dx*1.1,y+dy*1.1
        rot=90 if (c not in (0,9)) or r==0 else 0
        ax.text(tx,ty,lab,ha=ha,va=va,fontsize=8.5,fontweight='bold',rotation=rot,color=col if col!='#222' else '#000')
        ax.add_patch(Circle((x,y),0.16,fc=col,zorder=10))

fig,axs=plt.subplots(1,2,figsize=(18,8.2))
X,Y=board(axs[0],False,'Lado dos componentes (vista de cima)')
for net,ts in traces.items():   # trilhas por baixo, mostradas fantasma
    for t in ts: seg(axs[0],X,Y,t,color=netcol[net],lw=5,alpha=0.22,zorder=2)
components(axs[0],X,Y); wires_out(axs[0],X,Y,False)

X2,Y2=board(axs[1],True,'Lado da solda (vista de baixo — espelhada)')
for net,ts in traces.items():
    for t in ts:
        seg(axs[1],X2,Y2,t,color='#b8b8b8',lw=7,zorder=3)
        seg(axs[1],X2,Y2,t,color=netcol[net],lw=3,zorder=4)
# pontos de solda de todos os terminais
allpins=[(3,1),(7,1),(2,4),(6,4),(3,5),(7,5),(7,7),(7,8),(6,3),(7,3),(8,3),(6,6),(7,6),(8,6)]+list(pads)
for c,r in allpins: axs[1].add_patch(Circle((X2(c),Y2(r)),0.27,fc='#c0c0c0',ec='#666',zorder=5))
for (c,r),(lab,col) in pads.items():
    axs[1].text(X2(c),Y2(r)+0.42,curto[(c,r)],ha='center',va='bottom',fontsize=7.5,fontweight='bold',zorder=6,
                bbox=dict(fc='white',ec='none',alpha=0.7,pad=0.5))
for ax in axs:
    ax.set_xlim(-6.5,W+4.5); ax.set_ylim(-4.5,H+5.5); ax.set_aspect('equal'); ax.axis('off')

leg=[('V+ (3 V)','#d62728'),('GND','#333333'),('Coletor Q1','#1f77b4'),('Base Q1','#2ca02c'),
     ('Nó P (ponta −)','#ff7f0e'),('R5→LED','#9467bd'),('R2→RV1','#8c564b'),('RV1→VU +','#e377c2')]
for i,(l,c) in enumerate(leg):
    fig.text(0.53+0.055*i*1.6/1.6*1.0,0.06,'',)
from matplotlib.lines import Line2D
fig.legend([Line2D([0],[0],color=c,lw=4) for _,c in leg],[l for l,_ in leg],loc='lower center',ncol=8,fontsize=10,frameon=False,bbox_to_anchor=(0.5,0.02))
fig.text(0.5,0.975,'Versão 1 compacta — placa perfurada de 10 × 9 furos (25,4 × 22,9 mm)',ha='center',fontsize=16,fontweight='bold')
fig.text(0.5,0.085,'Buzzer e LED ficam presos na tampa, ligados por fios.  D1 e D2 (1N4148) soldados nos terminais do VU.  '
         'A chave SW1 fica entre o + das pilhas e o furo BAT +.',ha='center',fontsize=10.5,style='italic')
plt.subplots_adjust(left=0.01,right=0.99,top=0.9,bottom=0.11,wspace=0.05)
fig.savefig(sys.argv[1],dpi=110)
