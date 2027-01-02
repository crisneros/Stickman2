import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../../../engine')
from sound import *
M=Mix(__file__,44.4); p=M.put; L={k:load(k+'.wav') for k in 'bell eat cry'.split()}
def growl(d=.7): t=T(d); return np.sin(2*np.pi*(62*t+9*np.sin(2*np.pi*5*t)+4*np.sin(2*np.pi*13*t)))*np.sin(np.pi*t/d)*(1+.6*np.sin(2*np.pi*21*t))
def beep(d=.13): t=T(d); return np.sin(2*np.pi*1950*t)*np.minimum(1,(d-t)*60)
def ring(d=.9): t=T(d); return np.sin(2*np.pi*(950+180*np.sign(np.sin(2*np.pi*14*t)))*t)*(np.sin(2*np.pi*1.1*t)>-.2)
for c in (2.1,3.17,4.35,5.51,7.07,10.08,11.53,13.59,17.75,20.54,24.46,25.61,26.75,29.1,34.1,35.41,37.37,38.47,40.9): p(whoosh(),c-.12,-24)
[p(squeak(.1),.2+.5*i,-26) for i in range(4)]; p(pop(600),2.2,-12); p(pop(500),2.6,-15); p(ding(1700,.9),3.2,-11); p(ding(2200,.9),3.35,-14)
p(growl(.7),4.8,-5); p(whoosh(.35),5.85,-13); p(boom(55,.6),6.1,-5); [p(pop(330+25*(i%5),.06),7.2+.05*i,-16) for i in range(26)]
p(whoosh(.4),8.95,-12); p(boom(45,.8),9.22,-4); p(boing(),9.3,-12); p(squeak(.2),11.0,-20)
[p(beep(),x,-9) for x in (11.75,12.2,12.9,13.28,13.9,14.4,14.92,15.4,16.3)]; p(pop(260,.3),13.9,-16)
p(L['bell'],15.55,-7,1.0); p(ding(1400,.7),16.95,-9); p(pop(500),16.8,-12)
p(boom(48,.9),19.18,-5); p(ding(1300,.5),19.2,-8); p(pop(420),20.05,-13); p(ding(1900,.5),21.15,-13); p(pop(600),22.45,-13)
p(boom(50,.6),23.66,-4); p(click(),23.64,-4); [(p(boom(52,.5),x,-5),p(click(),x-.01,-5)) for x in (25.02,26.12)]
p(growl(.4)*.5,28.0,-18); p(L['eat'],29.15,-6,2.3); p(whoosh(.2),31.75,-12); p(L['eat'],31.6,-5,.8); p(pop(230,.25),32.42,-6)
p(boom(70,.4),32.55,-12); p(pop(700),33.5,-14); p(ring(1.2),34.12,-15); p(pop(500),35.5,-18)
[p(squeak(.05),37.5+.13*i,-27) for i in range(7)]; p(boom(42,1.1),40.22,-6); p(whoosh(.45,300,1800),41.2,-14); p(growl(.9),43.05,-4)
M.finish([(12.8,13.6,.3),(19.0,20.5,.5),(23.5,24.4,.4),(31.5,32.5,.3),(37.4,40.2,.35),(40.2,40.9,.05),(42.1,43.0,.2),(43.0,44.4,1.0)])
