import sys; sys.path.insert(0,__file__.rsplit('/',4)[0]+'/engine' if __file__.startswith('/') else 'engine')
from sound import *
import os; A=os.path.dirname(os.path.abspath(__file__))+'/../../'
M=Mix(__file__,41.94); p=M.put; L=lambda s: load(A+s)
def woo(d=.9,f=420): t=T(d); return np.sin(2*np.pi*np.cumsum(f+120*np.sin(np.pi*t/d)+9*np.sin(2*np.pi*6*t))/SR)*np.sin(np.pi*t/d)
water=lambda d: bp(rng.normal(size=int(d*SR)),900,6500)*np.minimum(1,np.minimum(T(d)/.08,(d-T(d))/.1))
p(woo(.8),.95,-19); p(squeak(.35),2.0,-20); p(ding(1000,.25),2.25,-10); [p(click(),2.6+.13*i,-22) for i in range(5)]; p(whoosh(.25),3.42,-18); p(ding(2300,.4),5.15,-14); [p(pop(900+70*i,.05),5.3+.2*i,-20) for i in range(7)]
p(whoosh(.45,300,3000),7.0,-14); p(L('trial/audio/feet.wav'),7.0,-9,1.9); p(whoosh(.5,300,3500),7.95,-9); p(water(1.3),8.95,-17); p(water(.5),10.5,-26); [p(pop(330+40*(i%2)),10.45+.26*i,-15) for i in range(5)]
p(woo(1.1,330),11.9,-14); p(boom(40,1.3),13.05,-4); p(woo(.9,600),13.1,-11); p(boom(48,1.0),14.5,-12); p(ding(520,.8),14.95,-15); [p(L('monday/audio/crunch.wav'),16.55+.5*i,-17,.3) for i in range(3)]; [p(pop(480+50*i),16.3+.35*i,-15) for i in range(4)]
p(whoosh(.25),18.45,-12); p(boom(52,.6),20.65,-9); p(woo(.7,300),20.7,-19); p(whoosh(.35,600,4500),21.95,-9); p(click(),22.25,-7); p(boom(42,1.3),23.72,-3); [p(ding(f,.3),t,-9) for f,t in ((700,24.57),(880,25.0),(1175,25.42))]; p(boom(50,.6),25.42,-8)
p(ding(1500,.3),26.40,-10); [p(ding(1900,.1),26.5+.17*i,-19) for i in range(5)]; p(pop(700),27.75,-10); p(L('trial/audio/feet.wav'),27.5,-9,1.25); [p(click(),28.85+.07*i,-14) for i in range(17)]; [p(ding(2600 if i%2 else 2200,.04),28.85+.22*i,-19) for i in range(6)]
p(whoosh(.35,200,1500),30.1,-10); p(boom(48,1.0),30.5,-3); [p(ding(2200+200*(i%3),.15),30.6+.08*i,-20) for i in range(4)]; p(L('goat/audio/shine.wav'),31.1,-10,1.1); p(woo(.9,500),31.1,-17)
p(click(),32.42,-5); p(whoosh(.15),32.4,-12); p(click(),33.2,-5); p(whoosh(.15),33.2,-12); p(L('goat/audio/cheer.wav'),33.95,-10,.9); [p(ding(880*(1.26**i),.3),34.0+.09*i,-10) for i in range(4)]; p(whoosh(.6,200,1800),34.95,-9); p(pop(300,.15),35.15,-9); p(whoosh(1.2,200,1500),36.05,-13); [p(ding(f,.9),37.4+.25*i,-14) for i,f in enumerate((1047,1319,1568,2093))]
[p(pop(260,.06),39.95+.19*i,-5) for i in range(3)]; p(boom(40,1.0),41.15,-3); p(woo(.7,280),41.15,-13)
M.finish([(12.9,14.0,.15),(18.0,19.8,.35),(23.3,24.5,.15),(30.1,31.0,.1),(39.3,41.94,.06)])
