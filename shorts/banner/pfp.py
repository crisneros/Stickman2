"""Channel profile picture: python3 shorts/banner/pfp.py OUT.png WIDTH SPP (square; YouTube crops it to a circle)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
def pfp(out, w, spp):
    reset('#ffffff',.55); n = 24; R0 = 3.2
    for i in range(n): a, b = [R(360*k/n) for k in (i, i+1)]; mesh([(0,0,0),(R0*math.cos(a),0,R0*math.sin(a)),(R0*math.cos(b),0,R0*math.sin(b))],[(0,1,2)],'#ffd52e' if i%2 else '#ffb81c',None,(0,1.3,1.5),emit=.12)
    y = you(); [ico((.085,.09,.085),'#3f9a5c',y.fore[d]) for d in (-1,1)]; y.a(1,84,34,122,hand=-20); y.a(-1,84,34,122,hand=-20); y.face(.3,1.0,-24,.065,(0,0),eye=1.28,blink=False,tilt=-5)
    for x, z, rx, rz, s in ((-.43,1.93,20,-28,.82),(.45,1.90,-15,24,.82)): bill('$100',None,(x,.45,z),(rx,rz,12),s)
    area((-1.4,-3,3),(0,0,1.5),120,1.4); area((1.8,-1.5,1.6),(0,0,1.5),35,1,'#ffd9a8'); area((0,1.0,3.4),(0,0,1.6),60,.8,'#ffffff')
    c = Cam(104); c.at((0,-3.05,1.72),(0,0,1.69),0); setup(w,spp); r = bpy.context.scene.render; r.resolution_x = r.resolution_y = w; r.image_settings.file_format = 'PNG'; r.filepath = os.path.abspath(out); bpy.ops.render.render(write_still=True)
pfp(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
