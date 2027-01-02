import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../../../engine')
from sound import *
M=Mix(__file__,45.3); p=M.put; L={k:load(k+'.wav') for k in 'cheer crash goat plane shine'.split()}
def rise(d,a=300,b=1500): t=T(d); return np.sin(2*np.pi*(a*t+(b-a)*t*t/(2*d)))*np.minimum(1,(d-t)*20)*.7
def fire(d): t=T(d); n=np.random.default_rng(3).normal(size=len(t)); n=np.convolve(n,np.ones(30)/30,'same'); return n*3*(1+.5*np.sin(2*np.pi*7*t))
def waves(d): t=T(d); n=np.random.default_rng(5).normal(size=len(t)); return np.convolve(n,np.ones(60)/60,'same')*4*(.6+.4*np.sin(2*np.pi*.45*t))
for c in (2.38,3.73,6.21,8.8,10.19,13.04,14.0,15.03,16.32,18.08,20.4,21.68,23.51,24.91,26.19,29.29,33.24,34.46,36.27,37.31,38.95,41.5): p(whoosh(),c-.12,-24)
p(pop(500),.5,-13); p(click(),2.78,-10); p(ding(1700,.6),2.8,-12); p(ding(2300,.7),4.75,-14)
p(whoosh(.3),5.35,-13); p(boom(60,.5),5.68,-5); p(L['goat'],5.85,-5,.8); p(pop(700),8.0,-10); p(ding(1500,.5),8.02,-13)
p(pop(420),9.4,-16); p(rise(.35),11.12,-15); p(pop(800),11.15,-12); [p(click(),12.0+.07*i,-13) for i in range(12)]; p(rise(.8,250,900),11.95,-19)
p(L['goat'],13.15,-7,.8); p(pop(450),14.45,-13); p(pop(600),15.15,-14); p(ding(900,.35),15.2,-13); p(ding(900,.35),15.4,-13)
p(L['cheer'],16.35,-12,1.9); [p(pop(330+70*i,.07),18.25+.16*i,-13) for i in range(7)]; p(ding(1900,.9),19.22,-7); p(boom(60,.5),19.2,-8)
p(rise(.25,500,900),20.9,-18); p(click(),22.78,-10); p(boom(55,.4),22.82,-10)
p(rise(.35,400,2000),23.55,-14); p(ding(2100,.8),23.88,-7); p(boom(55,.6),23.86,-7); p(squeak(.2),25.2,-22); p(boom(42,.9),26.76,-5)
p(L['shine'],27.6,-9,1.6); p(boom(45,.9),27.85,-7); p(pop(520),29.95,-12); p(L['goat'],30.2,-10,.6); p(whoosh(.45,300,1500),30.8,-11); p(boom(60,.5),31.3,-5)
p(rise(.75,1600,200),31.85,-13); p(L['crash'],32.42,-5,1.6); p(boom(38,1.2),32.5,-3); p(fire(1.25),33.24,-14); p(squeak(.2),33.5,-20)
[p(squish(),34.95+.39*i,-13) if 'squish' in globals() else p(pop(180,.12),34.95+.39*i,-12) for i in range(3)]; p(boom(90,.3),36.3,-12); [p(squeak(.05),36.45+.12*i,-28) for i in range(5)]
p(waves(7.9),37.35,-22); p(ding(1400,.9),38.2,-13); p(boom(42,.8),40.8,-8); p(click(),42.62,-12)
p(whoosh(.3),43.75,-12); p(boom(75,.35),44.0,-9); p(L['goat'],44.5,-3,.8)
M.finish([(11.0,11.6,.4),(22.8,23.4,.3),(26.75,27.5,.15),(31.3,32.4,.35),(32.5,33.2,.1),(36.2,37.2,.2),(42.6,43.9,.25),(43.95,45.3,1.0)])
