import sys; sys.path.insert(0,__file__.rsplit('/',4)[0]+'/engine' if __file__.startswith('/') else 'engine')
from sound import *
import os; A=os.path.dirname(os.path.abspath(__file__))+'/../../'
M=Mix(__file__,40.91); p=M.put; L=lambda s: load(A+s)
def flip(t): p(whoosh(.3,600,4000),t,-9); p(ding(1250,.3),t+.24,-10)
flip(.95); p(pop(420),2.55,-12); p(ding(1000,.25),3.66,-9); p(whoosh(.35,500,3000),5.75,-13); p(ding(900,.25),6.80,-8); p(ding(1130,.25),7.82,-8); p(boom(60,.5),8.95,-7); p(ding(600,.5),8.95,-9)
p(squeak(.3),10.0,-20); p(whoosh(.6,300,2500),10.95,-13); p(pop(1100,.06),11.9,-12); p(click(),12.16,-4); p(ding(420,.4),12.18,-10)
t=T(.34); p(np.sin(2*np.pi*(1500*t-1500*t*t))*np.sin(np.pi*t/.34)+.5*bp(rng.normal(size=len(t)),1500,7000),13.28,-5); [p(whoosh(.12,600,3000),14.06+.09*i,-12) for i in range(5)]; p(boom(44,1.1),14.5,-9); p(boom(40,1.2),16.2,-7); [p(squeak(.07),17.3+.13*i,-22) for i in range(8)]
p(whoosh(.3),18.7,-14); p(boom(55,.7),19.28,-6); p(ding(500,.4),19.3,-12); p(boom(38,1.4),19.95,-16); p(click(),21.05,-7); p(whoosh(.35,200,1500),21.1,-14); flip(21.98); [p(bp(rng.normal(size=int(.11*SR)),1800,7000)*np.sin(np.pi*T(.11)/.11),23.5+.13*i,-17) for i in range(7)]; p(pop(640),24.58,-8); p(ding(1400,.3),24.7,-9)
[p(ding(f,1.0),26.1+.22*i,-11) for i,f in enumerate((1047,1319,1568))]; p(L('goat/audio/cheer.wav'),26.15,-16,.8); p(boom(40,1.2),28.9,-10); flip(28.98); p(boom(46,1.0),31.0,-6); p(boing(.4),31.1,-16); p(pop(500),31.75,-13); [p(ding(1900+100*i,.12),32.65+.16*i,-17) for i in range(6)]
[p(ding(f,.5),33.72+.14*i,-9) for i,f in enumerate((1319,1047))]; p(L('goat/audio/shine.wav'),35.4,-10,.6); flip(36.08); p(boom(44,.7),37.35,-13); p(boom(44,.7),38.1,-13); p(ding(1700,.3),39.55,-13)
M.finish([(8.75,9.7,.3),(13.28,18.6,.02),(18.6,19.9,.3),(28.9,29.2,.1),(30.4,31.7,.25),(37.2,39.0,.08)])
