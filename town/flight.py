"""python3 flight.py full|prev : flights over the town, the first second of every video -> out/fly/<name>/%05d.jpg   several processes share the work"""
import sys,os,bpy,time;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);import town as W;from town import *
N=44
def day(): square('day',front=True)
def dusk(): square('dusk',front=True)
CR=[]
def people(b=1):
    """Captain and his friends on the square, others walk through the street"""
    global CR;h=captain((0,0,0));X=[folk(0,(-.95,.45,0),.2),folk(1,(.95,.5,0),-.2),folk(2,(-.45,1.1,0)),folk(4,(1.7,.9,0),-.3),grandpa((-1.75,.9,0),.3)];r=random.Random(4)
    Y=[(folk((1,4,5,2,0,3)[i%6],((2.25 if i%3 else -2.25)+r.uniform(-.12,.12),-7.5-2.3*i,0),(pi if i%2 else 0)),(1 if i%2 else -1),r.random()) for i in range(9)]
    def u(T):
        h.pose((.3,2.3+.25*sin(T*9)),(.2,.5),head=(-.05,0,0));h.face('joy',0,1,'open')
        for i,p in enumerate(X): p.pose((.2,2.2+.3*sin(T*10+i)),(.2,.2),z=.10*abs(sin(T*7+i)));p.face('joy',0,1,'open')
        for o,x,y,vx,vy in W.CARS: o.location.x=x+vx*T*1.7;o.location.y=y+vy*T*1.7
        for p,d,q in Y: p.walk(T+q,1.6);p.face('joy',0,1,'open')
    return u
def night():
    import memes;square('dusk',front=True);light((-1.5,-3.6,3.2),(0,0,1.2),75,1.6,(1,.80,.52));tone((.03,.05,.20),.9,(.10,.12,.36));[setattr(o.data,'energy',.9) or setattr(o.data,'color',(.60,.70,1)) for o in lib.S.objects if o.type=='LIGHT' and o.data.type=='SUN']
def lift():
    """first flight of 'in this world': cars, cows and people begin to float over the town"""
    square('day',front=True);import grav_shots as G;r=random.Random(3);global LIFT;LIFT=(G.junk([(r.choice((-1,1))*r.uniform(1.1,3.6),-27+1.7*i,1.0+r.uniform(0,3.2)) for i in range(16)]),[folk(i%7,(r.choice((-1,1))*r.uniform(1.,3.),-24+2.1*i,1.2+r.uniform(0,3)),r.uniform(-1,1)) for i in range(9)],G.hover)
LIFT=None
#  name: set, camera start (from,to), camera end (from,to), lens
FL=dict(a=(day,((0,-33,17),(0,2,1)),((0,-5.4,1.75),(0,0,1.5)),30),b=(day,((-19,-27,15),(2,5,0)),((-.5,-5.4,1.85),(0,0,1.5)),30),c=(day,((17,-20,20),(-3,6,0)),((.6,-5.4,1.85),(0,0,1.5)),30),w=(lift,((0,-33,14),(0,-4,1)),((0,-5.4,1.75),(0,0,1.5)),30),n=(night,((0,-33,17),(0,2,1)),((0,-5.4,1.75),(0,0,1.5)),30))
def show(n,w,h,spp):
    global LIFT;LIFT=None;S=W.setup(w,h,spp);random.seed(1);f,a,b,l=FL[n];f();pu=people();sc=S;sc.render.use_persistent_data=True
    def u(k):
        T=k*N/24;pu(T)
        if LIFT: LIFT[0](T,1.6-2.4*k);[LIFT[2](p,T,i) for i,p in enumerate(LIFT[1])]
        e=k**1.7*(1-.25*k**6)/.75 if k<1 else 1;C(a,b,min(1,e),l,l,shake=0,eas=False)
    return S,u
if __name__=='__main__':
    if sys.argv[1]=='prev':
        for n in sys.argv[2:] or FL:
            S,u=show(n,270,480,4)
            for j,k in enumerate((0,.5,.8,1)): u(k);S.render.filepath=D+'/out/fly/p_%s%d.jpg'%(n,j);t=time.time();bpy.ops.render.render(write_still=True);print('FRAME',n,round(time.time()-t,1),flush=True)
    else:
        for n in sys.argv[2:] or FL:
            d=D+'/out/fly/%s/'%n;os.makedirs(d,exist_ok=True);s=None
            for i in range(N):
                o=d+'%05d.jpg'%i
                try: os.close(os.open(o+'.lock',os.O_CREAT|os.O_EXCL))
                except FileExistsError: continue
                if os.path.exists(o): continue
                if not s: S,u=show(n,648,1152,5);s=1
                u(i/(N-1));S.render.filepath=o+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.rename(o+'.tmp.jpg',o)
