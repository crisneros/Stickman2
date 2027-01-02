import sys; sys.path.insert(0,__file__.rsplit('/',4)[0]+'/engine' if __file__.startswith('/') else 'engine')
from sound import *
import os; A=os.path.dirname(os.path.abspath(__file__))+'/../../'
M=Mix(__file__,40.77); p=M.put; L=lambda s: load(A+s)
p(ding(900,.3),.1,-14); p(pop(640),2.68,-9); p(click(),3.78,-7); p(click(),4.10,-7); [p(ding(1500+220*i,.25),5.4+.12*i,-16) for i in range(4)]
[p(ding(880*(1.26**i),.3),6.15+.14*i,-9) for i in range(5)]; p(L('goat/audio/cheer.wav'),7.2,-11,1.9); p(boom(60,.6),7.2,-7); p(boing(.4),9.2,-15); p(whoosh(.3),10.75,-12); p(squeak(.2),12.7,-16); p(whoosh(.25,1200,8000),13.28,-4); p(boom(90,.25),13.32,-7)
p(pop(300,.15),13.9,-12); p(pop(340),16.6,-15); [p(ding(700,.1),17.9+.16*i,-15) for i in range(3)]; p(whoosh(1.1,200,900),18.8,-15); p(L('lend20/audio/jet.wav'),19.8,-16,1.1); [p(whoosh(.25,300,1800),19.85+.3*i,-11) for i in range(4)]
p(boom(85,.25),21.05,-4); p(click(),21.05,-6); p(boom(85,.25),21.48,-4); p(click(),21.48,-6); p(whoosh(.9,200,800),22.0,-17); p(boing(.4),23.6,-16); p(whoosh(.3),24.6,-13); p(L('split/audio/eat.wav'),25.44,-8,.7)
p(ding(1100,.5),26.3,-13); p(boom(55,.6),28.35,-9); p(boom(48,.9),29.05,-5); [p(squeak(.12),29.4+.22*i,-22) for i in range(4)]; p(whoosh(.2,1500,7000),30.62,-9); p(whoosh(.2,1500,7000),30.92,-9)
[p(boom(120,.08),31.45+.12*i,-15) for i in range(12)]; p(L('goat/audio/cheer.wav'),33.5,-12,1.25); [p(ding(880*(1.26**i),.25),33.5+.1*i,-11) for i in range(4)]; p(boom(50,.9),34.86,-3); p(click(),34.86,-4); p(boom(44,.8),36.1,-9)
[p(pop(200,.08),37.05+.3*i,-17) for i in range(4)]; p(ding(1300,.5),39.65,-9); p(pop(520),39.65,-11)
M.finish([(5.9,6.5,.5),(12.9,13.9,.15),(20.9,22,1.2),(34.7,37.0,.12),(39.1,39.6,.3)])
