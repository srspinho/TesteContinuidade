import sys, schemdraw, schemdraw.elements as elm
from schemdraw.segments import Segment, SegmentCircle, SegmentText

class Buzzer(elm.Element2Term):
    def __init__(self, **kw):
        super().__init__(**kw)
        r=0.45
        self.segments.append(Segment([(0,0),(0.05,0)]))
        self.segments.append(SegmentCircle((r+0.05,0), r))
        self.segments.append(SegmentText((r+0.05,0),'BZ',fontsize=9,rotation=0,rotation_mode='anchor'))
        self.segments.append(Segment([(2*r+0.1,0)]))

schemdraw.config(fontsize=11)
d = schemdraw.Drawing(show=False); d.config(unit=2.5)
TOP=10
# --- bateria e chave ---
d += elm.Ground().at((-4.5,3))
d += elm.Battery().up().at((-4.5,3)).to((-4.5,6)).label(['BT1','2× AAA','3 V'],loc='bottom').reverse()
d += elm.Label().at((-4.95,5.0)).label('+',fontsize=14)
d += elm.Switch().up().at((-4.5,6)).to((-4.5,8.5)).label('SW1',loc='bottom')
d += elm.Line().up().at((-4.5,8.5)).to((-4.5,TOP))
d += elm.Line().right().at((-4.5,TOP)).to((19.6,TOP))
d += elm.Label().at((-4.2,TOP+0.4)).label('+3 V',halign='left')

# --- ramo do VU (em paralelo com R1) ---
d += elm.Dot().at((0,TOP))
d += elm.Resistor().down().at((0,TOP)).to((0,8)).label('R2\n4,7 kΩ',loc='bottom')
d += elm.Potentiometer().down().at((0,8)).to((0,5.6)).label('RV1\n22 kΩ\n(escala VU)',loc='bottom')
d += elm.Line().down().at((0,5.6)).to((0,5.3)); d += elm.Dot().at((0,5.3))
d += elm.MeterA().down().at((0,5.3)).to((0,2.8))
d += elm.Label().at((0.35,4.85)).label('+',fontsize=12)
d += elm.Label().at((0.75,3.75)).label('VU-meter\n≈225 Ω',halign='left')
d += elm.Dot().at((0,2.8))
d += elm.Line().down().at((0,2.8)).to((0,2.5))
d += elm.Line().right().at((0,5.3)).to((-1.4,5.3)) if False else elm.Line().left().at((0,5.3)).to((-1.3,5.3))
d += elm.Line().left().at((0,2.8)).to((-1.3,2.8))
d += elm.Dot().at((-0.65,5.3)); d += elm.Dot().at((-0.65,2.8))
d += elm.Diode().down().at((-0.65,5.3)).to((-0.65,2.8))
d += elm.Diode().up().at((-1.3,2.8)).to((-1.3,5.3))
d += elm.Label().at((-1.0,2.2)).label('D1, D2\n1N4148',fontsize=9)

# --- R1 e nó S ---
d += elm.Dot().at((3,TOP))
d += elm.Resistor().down().at((3,TOP)).to((3,6.5)).label('R1\n1 kΩ',loc='bottom')
d += elm.Line().down().at((3,6.5)).to((3,1.2))
d += elm.Line().right().at((0,1.2)).to((3,1.2)) 
d += elm.Line().down().at((0,2.5)).to((0,1.2))
d += elm.Dot().at((3,1.2)).label('S',loc='left',ofst=0.15)
d += elm.Line().down().at((3,1.2)).to((3,0.6))
d += elm.Dot(open=True).at((3,0.6)).label('PONTA + (vermelha)',loc='right',ofst=0.15)
d += elm.Resistor().down().at((3,0.3)).to((3,-1.7)).color('gray').linestyle(':').label('componente\ntestado',loc='bottom',color='gray')
d += elm.Dot(open=True).at((3,-2.0)).label('PONTA − (preta)',loc='right',ofst=0.15)
d += elm.Line().down().at((3,-2.0)).to((3,-2.6)); d += elm.Ground().at((3,-2.6))

# --- filtro de entrada ---
d += elm.Resistor().right().at((3,1.2)).to((7.5,1.2)).label('R6\n10 kΩ')
d += elm.Dot().at((7.5,1.2))
d += elm.Capacitor().down().at((7.5,1.2)).to((7.5,-1.2)).label('C1\n100 nF',loc='bottom')
d += elm.Ground().at((7.5,-1.2))

# --- comparador ---
op = elm.Opamp(leads=True).theta(0).anchor('in2').at((9.5,1.2)).label('U1A\nLM393',loc='center',ofst=(-0.35,0),fontsize=10)
d += op
d += elm.Line().right().at((7.5,1.2)).to(op.in2)
# referência
d += elm.Dot().at((6,TOP))
d += elm.Resistor().down().at((6,TOP)).to((6,5.5)).label('R7\n10 kΩ',loc='bottom')
d += elm.Dot().at((6,5.5)).label('REF',loc='left',ofst=0.15)
d += elm.Potentiometer().down().at((6,5.5)).to((6,3.0)).label('RV2\n500 Ω\n(limiar)',loc='bottom')
d += elm.Ground().at((6,3.0))
d += elm.Line().right().at((6,5.5)).to((8.8,5.5))
d += elm.Line().down().at((8.8,5.5)).to((8.8,op.in1[1]))
d += elm.Line().right().at((8.8,op.in1[1])).to(op.in1)
d += elm.Label().at((op.in1[0]+0.15,op.in1[1]+0.3)).label('2',fontsize=9)
d += elm.Label().at((op.in2[0]+0.15,op.in2[1]-0.3)).label('3',fontsize=9)
d += elm.Label().at((op.out[0]-0.2,op.out[1]+0.3)).label('1',fontsize=9)

# --- saída: PNP ---
ox,oy=op.out
d += elm.Resistor().right().at(op.out).to((ox+3.2,oy)).label('R8\n2,2 kΩ')
bx=ox+3.2
d += elm.Dot().at((bx,oy))
d += elm.Resistor().up().at((bx,oy)).to((bx,TOP)).label('R9\n10 kΩ',loc='bottom')
d += elm.Dot().at((bx,TOP))
q = elm.BjtPnp(circle=True).theta(0).anchor('base').at((bx+1.3,oy)).label('Q1\nBC557',loc='right')
d += q
d += elm.Line().right().at((bx,oy)).to(q.base)
ex,ey=q.emitter; cx,cy=q.collector
top_pin = q.emitter if ey>cy else q.collector
bot_pin = q.collector if ey>cy else q.emitter
d += elm.Line().up().at(top_pin).to((top_pin[0],TOP)); d += elm.Dot().at((top_pin[0],TOP))
X=bot_pin[0]
d += elm.Line().down().at(bot_pin).to((X,-0.3)); d += elm.Dot().at((X,-0.3))
d += Buzzer().down().at((X,-0.3)).to((X,-2.6)).label('BZ1\nativo 3 V',loc='bottom')
d += elm.Label().at((X-0.3,-0.75)).label('+',fontsize=12)
d += elm.Ground().at((X,-2.6))
d += elm.Line().right().at((X,-0.3)).to((X+2.5,-0.3))
d += elm.Resistor().down().at((X+2.5,-0.3)).to((X+2.5,-2.0)).label('R5\n100 Ω',loc='bottom')
d += elm.LED().down().at((X+2.5,-2.0)).to((X+2.5,-3.8)).label('LED1',loc='bottom')
d += elm.Ground().at((X+2.5,-3.8))
d += elm.Line().right().at((top_pin[0],TOP)).to((X+2.5,TOP))

# --- alimentação do U1 ---
px=X+2.5
d += elm.Dot().at((px,TOP))
d += elm.Capacitor().down().at((px,TOP)).to((px,7.5)).label('C2\n100 nF',loc='bottom')
d += elm.Ground().at((px,7.5))
d += elm.Label().at((ox-0.5,-2.6)).label('U1: pino 8 = +3 V   pino 4 = GND\nC2 junto aos pinos 8 e 4\nU1B sem uso: pinos 5 e 6 ao GND, 7 aberto',fontsize=9,halign='center')

d += elm.Label().at((9,-5.2)).label('Testador de continuidade com LM393 — limiar ajustável 0 a ~45 Ω, independente da carga das pilhas',fontsize=13)
d.save(sys.argv[1], dpi=200)
