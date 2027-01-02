import sys; sys.path.insert(0,__file__.rsplit('/',4)[0]+'/engine' if __file__.startswith('/') else 'engine')
from sound import *
import os; A=os.path.dirname(os.path.abspath(__file__))+'/../../'
M=Mix(__file__,42.82); p=M.put; L=lambda s: load(A+s)
water=lambda d: bp(rng.normal(size=int(d*SR)),700,5000)*np.minimum(1,np.minimum(T(d)/.1,(d-T(d))/.15))
def plop(t,g=-9): p(pop(260,.12),t,g); p(water(.35),t,g-10)
honk=lambda d: sum(np.sign(np.sin(2*np.pi*f*T(d)))*.25+np.sin(2*np.pi*f*T(d))*.5 for f in (415,523))*np.minimum(1,np.minimum(T(d)/.01,(d-T(d))/.04))
def grab(t,k): plop(t+.45); p(ding(1900+220*k,.35),t+.62,-7); p(ding(2500+220*k,.3),t+.70,-11)
p(water(2.4),.0,-26); p(squeak(.12),.75,-16); p(ding(1900,.3),1.1,-15); [p(ding(500,.1),2.7+.3*i,-17) for i in range(4)]; p(click(),2.95,-12); p(water(2.5),4.15,-26); [p(ding(1800+300*(i%4),.25),4.7+.16*i,-15) for i in range(9)]; p(boom(50,.9),5.57,-10)
grab(6.64,1); [p(pop(420+60*(i%2)),8.0+.196*i,-13) for i in range(7)]; p(whoosh(.2),9.38,-10); p(pop(180,.25),9.45,-4); p(boom(60,.5),9.45,-8); p(boing(.35),9.9,-8); p(boom(70,.3),10.25,-7); [p(ding(f,.5),10.6+.2*i,-14) for i,f in enumerate((1047,1319,1568,2093))]; plop(11.6,-12); grab(11.90,2)
[p(squeak(.07),13.3+.35*i,-20) for i in range(3)]; p(L('goat/audio/shine.wav'),13.5,-16,.7); p(whoosh(.45,300,3500),14.55,-8); p(boing(.4),15.05,-10); p(ding(2600,.5),15.28,-9); p(boom(50,.6),15.1,-9); grab(16.05,3)
[p(ding(1500+300*(i%3),.15),17.4+.15*i,-17) for i in range(6)]; p(whoosh(.25),18.6,-9); p(pop(180,.25),18.68,-3); p(boom(52,.7),18.68,-6)
def rib(t,g=-6):
    for o in (0,.16): x=T(.14); p(np.sign(np.sin(2*np.pi*(150+60*x/.14)*x))*(.5+.5*np.sin(2*np.pi*38*x))*np.sin(np.pi*x/.14),t+o,g)
rib(19.22); p(boom(42,1.1),20.55,-10); [p(whoosh(.1,600,3000),20.1+.12*i,-15) for i in range(4)]; p(boom(58,.5),22.24,-8); p(ding(600,.3),22.24,-14); rib(22.95,-12); p(boom(58,.5),23.67,-8); p(ding(600,.3),23.67,-14)
p(whoosh(.35),24.85,-10); p(boom(40,1.4),25.0,-3); rib(25.72,-5); p(whoosh(.12,800,5000),25.78,-12); [p(ding(700,.1),26.5+.16*i,-14) for i in range(5)]; p(whoosh(.3),27.55,-9); [p(pop(260+30*(i%3),.1),28.0+.05*i,-11) for i in range(9)]; p(water(.5),28.0,-14); [p(ding(2000+150*i,.15),27.7+.06*i,-16) for i in range(7)]
[p(ding(f,.7),29.1+.3*i,-17) for i,f in enumerate((1047,1175,1319,1568,1760))]; [p(pop(190+25*i,.2),30.78+.07*i,-4) for i in range(4)]; p(boom(48,.9),30.8,-4); p(bp(rng.normal(size=int(1.1*SR)),200,700)*np.sin(np.pi*T(1.1)/1.1),31.34,-20); p(L('goat/audio/cheer.wav'),32.5,-10,.9)
[p(ding(f,.16),33.45+.17*i,-15) for i,f in enumerate((1319,1568,1319,1760,1568,1976,1760))]; p(boom(42,1.2),35.6,-3); p(ding(440,.5),35.62,-11); p(honk(.16),37.0,-9); p(honk(.42),37.22,-8)
p(boom(50,.8),38.15,-6); p(L('car/audio/sputter.wav'),37.95,-15,2.9); p(honk(.12),40.3,-15); p(L('goat/audio/shine.wav'),41.85,-9,.7); p(ding(2400,.5),41.9,-9)
M.finish([(9.4,10.6,.3),(20.0,21.6,.15),(24.9,26.4,.08),(28.5,30.7,.4),(30.7,32.4,.05),(35.0,37.9,.05)])
