import sys; sys.path.insert(0,__file__.rsplit('/',4)[0]+'/engine' if __file__.startswith('/') else 'engine')
from sound import *
import os; A=os.path.dirname(os.path.abspath(__file__))+'/../../'
M=Mix(__file__,48.07); p=M.put; L=lambda s: load(A+s)
def flut(t,n=6,g=-17): [p(bp(rng.normal(size=int(.05*SR)),1500,6000)*np.sin(np.pi*T(.05)/.05),t+.07*i,g) for i in range(n)]
def dice(t,n=6): [p(click(),t+.11*i*(1+.06*i),-6-1.2*i) for i in range(n)]; [p(pop(420+60*(i%3),.04),t+.11*i*(1+.06*i),-13-i) for i in range(n)]
flut(.9,12,-15); p(ding(1400,.25),1.65,-11); p(whoosh(.3),2.55,-15); [p(pop(500+80*i),2.75+.18*i,-15) for i in range(4)]; flut(4.2,2,-10); p(ding(900,.25),4.25,-11)
p(boom(50,.9),5.3,-9); flut(5.3,24,-17); p(boom(44,1.1),6.62,-5); [p(ding(1000*(1.26**i),.3),6.7+.08*i,-10) for i in range(4)]; p(whoosh(.3),7.5,-15); flut(10.0,10,-14); p(pop(600),10.1,-14); p(squeak(.12),11.15,-14); p(ding(2200,.3),11.3,-15)
dice(12.1,6); [p(pop(520+120*i,.06),13.22+.16*i,-6) for i in range(3)]; p(boom(52,.7),13.72,-7); flut(14.5,7,-13); p(boom(42,1.1),15.18,-4); p(ding(440,.5),15.2,-11); p(boing(.35),16.65,-14); [p(whoosh(.06,800,4000),16.9+.09*i,-25) for i in range(12)]
p(whoosh(.3),19.15,-12); p(ding(1300,.35),19.28,-9); p(whoosh(.4),20.3,-12); p(pop(700),20.35,-10); p(squeak(.2),20.75,-18); p(click(),21.75,-7); p(pop(560),22.0,-12)
p(L('car/audio/race.wav'),22.66,-10,1.8); p(ding(1200,.3),24.78,-11); p(whoosh(.7,300,3500),25.46,-9); p(L('car/audio/crash.wav'),26.12,-7,1.2); p(boom(38,1.3),26.12,-2)
p(whoosh(.35,300,4000),27.25,-7); p(L('car/audio/clatter.wav'),27.45,-7,1.3); flut(27.5,9,-16); p(boom(55,.5),28.2,-8); p(pop(480),28.78,-9); clang=lambda: ding(520,.7)+.7*ding(777,.7)+.5*ding(1213,.7); p(clang(),29.25,-5); p(boom(48,.7),29.25,-5); p(clang(),30.1,-3); p(boom(40,1.3),30.1,-2)
p(boom(60,.4),31.6,-12); p(boom(60,.4),32.0,-12); [p(ding(f,.5),34.6+.22*i,-14) for i,f in enumerate((523,466,392))]; p(L('mom/audio/sob.wav'),34.9,-17,.5); [p(click(),35.8+.15*i,-12) for i in range(4)]; p(ding(900,.25),37.8,-14)
[p(click(),38.4+.09*i,-13) for i in range(14)]; p(ding(700,.6),38.45,-9); dice(40.0,6); p(boom(46,.9),40.74,-5); [p(ding(880*(1.26**i),.35),40.78+.08*i,-8) for i in range(5)]; p(L('goat/audio/cheer.wav'),41.4,-9,1.0)
p(pop(300,.1),43.24,-7); p(ding(1480,.35),43.26,-7); p(ding(1976,.5),43.38,-8); p(whoosh(.25),44.38,-10); p(pop(600),44.44,-8); p(squeak(.1),46.58,-16); p(whoosh(.25),47.05,-12); p(ding(1300,.25),47.1,-8); p(ding(1700,.5),47.2,-8)
M.finish([(6.6,7.3,.3),(11.5,12.1,.3),(15.1,16.5,.15),(23.1,23.7,.3),(26.1,26.95,.2),(29.9,32.5,.06),(32.5,38.3,.35),(43.2,46.0,.06)])
