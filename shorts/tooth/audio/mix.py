import sys; sys.path.insert(0,__file__.rsplit('/',4)[0]+'/engine' if __file__.startswith('/') else 'engine')
from sound import *
import os; A=os.path.dirname(os.path.abspath(__file__))+'/../../'
M=Mix(__file__,44.34); p=M.put; L=lambda s: load(A+s)
[p(ding(1800+300*i,.3),.1+.09*i,-17) for i in range(4)]; p(pop(700),2.72,-7); p(ding(2100,.3),2.80,-14); [p(squeak(.08),3.4+.25*i,-26) for i in range(3)]; p(boom(70,.3),4.05,-10); p(whoosh(.35),4.9,-14); p(boing(.4),6.1,-12); p(pop(800),6.88,-8); p(ding(1500,.5),6.95,-8)
[p(pop(500+120*i),8.2+.22*i,-12) for i in range(3)]; p(ding(900,.3),9.72,-12); p(boom(52,.8),9.75,-9); [p(pop(300+90*(i%5),.06),10.95+.09*i,-15) for i in range(12)]; p(L('monday/audio/crunch.wav'),12.05,-9,.8); p(L('monday/audio/crunch.wav'),12.95,-11,.7); p(bp(rng.normal(size=SR),900,6000),13.72,-20,.98); p(squeak(.2),14.1,-18)
[p(click(),15.80+.07*i,-9) for i in range(10)]; [p(pop(900+60*i,.05),15.80+.07*i,-15) for i in range(10)]; p(boom(50,.8),16.45,-7); p(L('goat/audio/cheer.wav'),17.45,-12,.85); [p(ding(880*(1.26**i),.25),17.5+.1*i,-10) for i in range(4)]; p(ding(1300,.4),18.45,-13)
[p(squeak(.12),19.5+.27*i,-17) for i in range(6)]; p(bp(np.sin(2*np.pi*2600*T(.9))*(1+.4*np.sin(2*np.pi*38*T(.9)))+.3*rng.normal(size=int(.9*SR)),1500,7000),21.5,-21); p(boom(46,1.0),24.24,-4); p(ding(700,.3),24.3,-12); [p(ding(700,.1),25.75+.16*i,-15) for i in range(3)]
[p(ding(1800+200*i,.2),29.05+.1*i,-19) for i in range(3)]; [p(boom(130,.06),31.3+.2*i,-20) for i in range(6)]; p(boom(42,1.3),32.7,-7); [p(ding(1400+250*i,.3),34.1+.09*i,-13) for i in range(4)]; p(L('car/audio/kick.wav'),35.12,-4,.6); p(boom(58,.6),35.2,-4)
p(L('goat/audio/shine.wav'),36.2,-9,1.0); p(boing(.5),38.3,-11); [p(pop(420),37.4+.5*i,-18) for i in range(2)]; p(boom(50,.5),39.95,-9); p(ding(2400,.6),41.25,-8); p(whoosh(.25),42.95,-14)
M.finish([(6.5,6.9,.2),(15.6,16.9,.25),(24.0,25.0,.15),(32.5,34.7,.5),(35.1,36.3,.05),(39.9,41.0,.4),(42.0,42.5,.3)])
