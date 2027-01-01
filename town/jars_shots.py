"""shots of "jars": the shop where people pay with memories, the family photos, the two little boys in the big jar"""
from shadow_shots import *
import w3
KEEP=STILL=()
SH=[(0,0,'flyj'),(0,3,'nomoney'),(0,8,'payjar'),(1,0,'stream'),(1,7,'injar'),(1,13,'blank_'),(2,0,'sneak'),(2,4,'chairg'),(3,0,'tableq'),(4,0,'tcar'),(4,6,'tmath'),(4,9,'bestday'),(5,0,'nevers'),(5,8,'thoughtj'),(6,0,'weird_'),(6,5,'dinner'),(6,11,'evday'),(7,0,'brush'),(7,7,'photos'),(7,11,'photo2'),(8,0,'okay_'),(8,3,'pizzag'),(9,0,'toshop'),(9,6,'skate'),(10,0,'again'),(11,0,'againq'),(12,0,'sawit'),(12,5,'bigjar'),(12,12,'mytag'),(13,0,'whatsell'),(14,0,'expens'),(15,0,'sick_'),(15,8,'medic'),(16,0,'paid_'),(16,3,'wokeup'),(17,0,'intoj'),(17,5,'boys'),(17,8,'sroom'),(17,10,'sjokes'),(17,12,'smom'),(18,0,'oneme'),(18,5,'other'),(19,0,'notfr'),(19,5,'brother'),(20,0,'allknew'),(20,3,'dinner2'),(20,11,'smiles'),(21,0,'openit'),(21,7,'gone_'),(22,0,'dancing'),(22,4,'putback'),(23,0,'waiting'),(24,0,'yougood'),(25,0,'broc'),(25,1,'flashb'),(25,7,'gotit'),(26,0,'yeah_'),(26,4,'brot2'),(27,0,'silent_'),(27,8,'cried'),(28,0,'walkh'),(28,3,'lastj')]
def tw(l,w,sh):
    import json
    try: J=json.load(open(D+'/out/jars/time.json'))['lines'];s=next(x for x in SH if x[2]==sh);return J[l]['w'][w][1]-J[s[0]]['w'][s[1]][1]+.08
    except Exception: return 1.
CO=((1,.55,.12),(.25,.60,1),(1,.28,.50),(.30,.90,.45),(.70,.38,1));GLOW=(1,.66,.28);COLD_=(.45,.60,1)
CALM=((.1,.1),(.1,.1))
# ------------------------------------------------------------------ things
def mj(c=0):
    """a memory in a jar, as one mesh"""
    def f():
        g=mat('jgl',(.75,.88,.95),.06,alpha=.16);cyl((0,0,.17),.135,.30,g,None,v=20,bev=.03);cyl((0,0,.37),.115,.07,mat('rustlid',(.50,.30,.14),.4,.8),None,v=20,bev=.012);sph((0,0,.155),(.085,.085,.100),mat('jcx%d'%c,CO[c],.5,emit=1.7),None,seg=14);sph((0,0,.155),(.112,.112,.128),mat('jhx%d'%c,CO[c],.5,emit=.9,alpha=.35),None,seg=14);box((0,-.137,.15),(.15,.008,.075),mat('vilt',(.90,.82,.62),.9),None,0)
    return one(f)
def handjar(c=0,s=1.2,loc=(0,-.56,.95),lt=12):
    e=emp(loc);o=put(mj(c),0,0);o.parent=e;e.scale=(s,)*3;L=light((0,0,0),(0,0,-1),lt,.06,CO[c],'POINT') if lt else None
    if L: L.parent=e;L.location=(0,-.35,.30)
    return e,L
def shop(k=1.,man=True,big=False,hx=None,desk=True):
    """the shop: dark wood, hundreds of glowing jars, a counter"""
    WL[0]=1;air(None,0);world((.16,.15,.28),.5);w=mat('sbdc',(.30,.17,.08),.8);d=mat('sbde',(.38,.22,.11),.7);box((0,-2,-.05),(16,8,.1),mat('hf',(.30,.16,.08),.6),None,0);box((0,2.1,4.5),(16,.2,9),mat('sbdk',(.16,.09,.05),.9),None,0);J=[mj(i) for i in range(5)];r=random.Random(7)
    for z in(.55,1.18,1.81,2.44,3.07):
        if big and z==1.81: [box((q*3.35,1.78,z),(5.5,.46,.06),d,None,.01) for q in(-1,1)]
        else: box((0,1.78,z),(12.2,.46,.06),d,None,.01)
        for i in range(30):
            x=-5.8+.40*i+r.uniform(-.05,.05)
            if big and abs(x)<.62 and 1.1<z<2.3: continue
            if r.random()<.92: put(J[r.choice((0,0,1,2,3,4))],x,1.74+r.uniform(-.05,.05),z+.03,r.uniform(-.3,.3),r.uniform(.95,1.3))
    for x in(-3.1,-1.05,1.05,3.1): box((x,1.95,1.9),(.08,.3,3.6),w,None,.01)
    light((0,.9,3.4),(0,1.8,1.2),60*k,1.6,(1,.70,.36));light((-1.9,-3.0,2.8),(0,0,1.3),120*k,.6,(1,.72,.40));light((2.4,-1.2,2.6),(0,.4,1.3),60*k,.6,(.55,.50,1))
    if desk: box((0,.75,.48),(3.6,.62,.96),w,None,.03);box((0,.72,.99),(3.8,.78,.07),d,None,.02)
    f=None
    if man: f=finn((.55,1.22,0),0,scarf=None) if 0 else finn((.55,1.22,0),0)
    return f
def boys(p,s=.25,loc=(0,0,.05)):
    """the two little boys inside the big jar"""
    a=hero((0,0,0),-.25);g=gregg((0,0,0),.25);X=[a,g]
    for i,q in enumerate(X): q.r.parent=p;q.r.scale=(s,)*3;q.r.location=(loc[0]+(-1,1)[i]*.055*s/.17,loc[1],loc[2])
    return X
def bigj(loc=(0,0,0),s=2.6,lt=18,kids=True,tag=True):
    e,c,L=jar(loc,None,s,lt=lt);X=[]
    if kids: [setattr(o,'hide_render',True) for o in c];X=boys(e,.145,(0,0,.035));sph((0,.085,.17),(.118,.02,.140),flat('shadjcw',(1,.56,.16),1.25),e,seg=20);q=light((0,0,0),(0,0,-1),3.2*(s/2.5)**2,.05,(1,.82,.55),'POINT');q.parent=e;q.location=(0,-.085,.27)
    if tag: q=emp((0,-.150,.035),e,(-.02,0,.03));box((0,0,0),(.20,.010,.065),mat('vilt',(.90,.82,.62),.9),q,0);word('CAPTAIN',(0,-.007,-.0),.042,mat('ktx',INK),q,ext=.001)
    return e,X,L
def play(X,T,i0=0):
    """6-7 hands"""
    for i,p in enumerate(X): q=sin(T*8+i*1.2);p.pose((1.15+.35*q,-.05),(1.15-.35*q,-.05),z=.03*abs(sin(T*8)),head=(-.05,.08*sin(T*4+i),0));p.face('joy',.3+.3*abs(sin(T*7+i)),1,'happy' if int(T*1.3+i)%2 else 'open')
def dust_(a,b,n=26,col=(1,.66,.22),r=.022):
    """a stream of light points from a to b"""
    m=mat('mots%.1f'%col[2],col,.5,emit=2.4);q=random.Random(3);P_=[(sph((0,0,0),r*q.uniform(.5,1.4),m,None,seg=8),q.random(),q.uniform(0,6.3),q.uniform(.02,.09)) for _ in range(n)]
    def f(T,on=1.):
        for o,p,w,d in P_:
            u=(p+T*.75)%1;h=.42*sin(pi*u);o.location=(lerp(a[0],b[0],u)+d*cos(w+T*3),lerp(a[1],b[1],u)+d*sin(w+T*2)*.6,lerp(a[2],b[2],u)+h+d*sin(w+T*4));o.hide_render=u>on
    return f
def sneaks(p):
    """new, glowing sneakers"""
    m=mat('snk',(.10,.95,1),.4,emit=.9)
    for o in p.obj['legs']:
        if o.data.materials[0].name.startswith(p.k+'legss'): o.data.materials[0]=m
def chair3(x,y,rz=0,s=1.): e=emp((x,y,0),None,(0,0,rz));e.scale=(s,)*3;m=mat('sbdq',(.55,.20,.08),.6);box((0,0,.42),(.56,.56,.07),m,e,.02);[box((dx*.23,dy*.23,.20),(.07,.07,.40),m,e,.01) for dx in(-1,1) for dy in(-1,1)];[box((0,.25,.62+.17*i),(.56,.05,.10),m,e,.01) for i in range(3)];[box((dx*.25,.25,.72),(.06,.06,.60),m,e,.01) for dx in(-1,1)];return e
def minip(who,x,y,z,p,k=.34,rz=0,**kw):
    """a flat little person for a photo"""
    q=who((0,0,0),rz,**kw);e=emp((x,y,z),p);e.scale=(k,.06*k,k);q.r.parent=e;nosh(q);return q
def photo3(x,z,kind=0,s=1.,y=1.24):
    """family photo in a frame; Greg is on every one"""
    e=emp((x,y,z));e.scale=(s,)*3;g=mat('gold3',(1,.62,.14),.28,1);box((0,.02,0),(1.36,.06,.98),g,e,.03);bk=((.45,.72,.90),(.95,.72,.45),(.35,.60,.38))[kind];flat('phb%d'%kind,bk,.42);box((0,-.02,0),(1.22,.02,.84),mat('phb%d'%kind),e,0)
    F=-.40;Q=[minip(mama,.0,-.05,F,e,.40),minip(hero,-.34,-.06,F,e,.36),minip(gregg,.34,-.06,F,e,.36),minip(lily,-.02,-.08,F-.0,e,.27)]
    if kind==0: box((0,-.035,-.33),(1.22,.01,.18),flat('phs',(.95,.80,.50),.5),e,0);sph((.48,-.035,.30),(.09,.006,.09),flat('phy',(1,.85,.25),1.1),e,seg=20)
    if kind==1: [p.hat_('party') for p in Q]
    if kind==2: [tube([(-.55,-.035,.1*i),(.55,-.035,.1*i+.05)],.004,flat('pht',(.2,.35,.2),.5),e) for i in(1,2,3)]
    for i,p in enumerate(Q): p.pose((.2,.25) if i else (.3,.7),(.2,.25) if i else (.3,.7));p.face('joy',.3,1,'happy' if (i+kind)%2 else 'open')
    Q[2].pose((.2,.3),(.3,2.6));Q[1].pose((.3,2.6),(.2,.3));return Q
def din(grow=False):
    """dinner at home: everybody at the table, Greg too"""
    H=Home3('night');table(False);l=lily((-.98,.18,Z),.25);h=hero((-.33,.20,Z));g=gregg((.36,.20,Z));m=mama((1.05,.22,Z),-.25);P_=[h,l,m,g];pz((.05,-.55,Z+.77),.9);pl=mat('vilpl',(.90,.90,.92),.3);[cyl((x,-.72,Z+.77),.15,.02,pl,None,v=24) for x in(-.72,.70)];light((0,-2.6,2.5),(0,.2,1.3),60,.8,(1,.80,.55));return P_
def eat(p,T,i=0):
    a=.5+.5*sin(T*5+i);p.pose((.9,-.15),(1.0+.9*a,-.55*a),head=(.10*(1-a),0,0));p.face('joy',.5*abs(sin(T*11+i)),1,'happy' if int(T*1.2+i)%2 else 'open')
def front_(k=1.):
    """the front of the shop at night"""
    brick(.8*k);box((0,1.25,1.15),(1.25,.14,2.3),mat('sbdk',(.16,.09,.05),.9),None,.02);d=emp((-.50,1.15,0));box((.5,0,1.1),(1.0,.08,2.1),mat('sbdq',(.45,.14,.07),.6),d,.01);box((.5,-.05,1.55),(.62,.03,.75),mat('pnw',(1,.66,.28),.4,emit=1.3),d,.01);sph((.88,-.09,1.0),.05,GOLD(),d,seg=14);word('MEMORY SHOP',(0,1.16,2.62),.34,mat('sgnl',(1,.70,.25),.5,emit=3.2));J=[mj(i) for i in(0,1,2)];[put(J[i%3],d_*(1.05+.34*i),1.10,.34,0,1.15) for i in range(3) for d_ in(-1,1)];light((0,.2,2.4),(0,-.6,.8),50*k,.5,GLOW);return d
def warmair():
    air((1,.55,.20),.030);light((0,-3.4,2.6),(0,.2,1.),150,1.2,(1,.72,.38));return Motes((0,-.3,1.4),(3.6,1.8,2.4),90,r=.011)
def kids(ax=-.34,gx=.34,y=0,z=0,s=.66,ra=.12,rg=-.12):
    a=hero((ax,y,z),ra);g=gregg((gx,y,z),rg);[setattr(p.r,'scale',(s,)*3) for p in(a,g)];return a,g
def bed(x=0,y=.2,w=1.7,cb=(.20,.36,.62)):
    """a bed with its head at the wall"""
    o=mat('sbdw',(.55,.34,.18),.6);box((x,y+.9,.62),(w+.16,.10,1.15),o,None,.04);box((x,y,.26),(w,1.9,.38),o,None,.04);box((x,y,.50),(w-.08,1.84,.18),mat('clow',(.94,.92,.88),.95),None,.06);box((x,y+.66,.68),(w-.35,.40,.24),mat('clop',(.90,.90,.95),.95),None,.08);return box((x,y-.42,.66),(w+.04,1.12,.30),mat('clob%.2f'%cb[0],cb,.95),None,.10)
# ------------------------------------------------------------------ 0
def flyj():
    daystreet();J=[mj(i) for i in range(5)];X=[];r=random.Random(2)
    for i in range(8): x,y=((-1)**i)*(.55+.7*(i%3)),-1.5+1.7*i;p=one_(i*3+1,(x,y,0),0 if i%2 else pi);e=emp((0,-.40,.58),p.b);o=put(J[i%5],0,0);o.parent=e;e.scale=(1.1,)*3;X.append(p)
    c=S3(((1.9,-9.5,8.2),(0,9,.5)),((.4,-5.4,2.4),(0,9,1.6)),24,f=0)
    def u(k,t,T):
        for i,p in enumerate(X): p.walk(T+i*.3,1.1,.45);[setattr(a,'rotation_euler',(-1.0,(-1,1)[j]*.15,0)) for j,a in enumerate(p.arm)];p.face('happy',0,1,'open');p.r.location.y=p.x0.y+(.7 if p.rz else -.7)*T
        c(ease(k),T)
    return u
def nomoney():
    f=shop();h=hero((-.70,-.30,0),1.35);f.r.rotation_euler[2]=-.5;M_=emp((-.10,-.36,1.02));[box((.03*i,.012*i,.02*i),(.34,.015,.18),mat('vilm',(.35,.70,.35),.8),M_,0,(-.3,.1*i-.15,.1*i)) for i in range(4)];c=S3(((-.5,-3.9,1.55),(0,.2,1.30)),((.05,-3.0,1.55),(0,.3,1.36)),27,focus=at(f),f=2.4)
    def u(k,t,T): h.pose((.1,.1),(1.35,-.2));f.pose((1.1,-.1),(1.1+.1*sin(T*9),.15),head=(.05,0,.28*sin(T*8)*ease(t*3)));f.face('neutral',0,1,'open');f.look(-.5,0);M_.location.x=-.10+.05*sin(T*6);c(ease(k),T)
    return u
def payjar():
    f=shop();f.r.location.x=.78;f.r.rotation_euler[2]=-.35;p=one_(1,(-.45,-.30,0),.35);e,L=handjar(0,1.2,(.26,.50,1.03),12);s=dust_((-.42,-.50,1.62),(.26,.50,1.50));q=e.children[0];c=S3(((.5,-3.3,1.5),(0,0,1.4)),((.1,-2.4,1.5),(0,0,1.45)),27,focus=at(p),f=2.4)
    def u(k,t,T): s(T);p.pose(*CALM,head=(-.10,0,.03*sin(T*30)));p.face('shock',0,1,'shut');f.pose((1.3,-.1),(1.2,.1),head=(.1,0,0));f.face('happy',0,1,'open');f.look(-.4,-.3);c(k,T)
    return u
# ------------------------------------------------------------------ 1
def stream():
    shop(.7,False);p=one_(4,(0,-.35,0),0);s=dust_((0,-.62,1.62),(1.1,-1.3,1.75),40,r=.018);light((.5,-1.3,1.9),(0,-.4,1.5),26,.2,GLOW);c=S3(((-.35,-2.4,1.5),(.05,-.3,1.5)),((-.15,-1.75,1.55),(.06,-.3,1.55)),28,focus=at(p),f=1.4)
    def u(k,t,T): s(T);p.pose(*CALM,head=(-.14,.05*sin(T*25),0));p.face('shock',.3,1,'open',1.1);p.look(.5,.9);c(ease(k),T)
    return u
def injar():
    shop(.45,False);e,L=handjar(0,2.2,(0,.42,1.02),12);o=e.children[0];lid=emp((0,0,.37),e);cyl((0,0,.03),.125,.07,mat('rustlid2',(.60,.36,.16),.4,.8),lid,v=24,bev=.012);s=dust_((-.9,.1,2.3),(0,.42,1.5),34,r=.016);w=tw(1,11,'injar');c=S3(((.4,-1.4,1.65),(0,.4,1.45)),((.1,-.85,1.5),(0,.4,1.42)),30,focus=(0,.3,1.4),f=1.6)
    def u(k,t,T): s(T,1. if t<w else 0);q=ease((t-w+.15)/.15);lid.location=(.12*(1-q),0,.40+.45*(1-q));lid.rotation_euler=(0,.5*(1-q),0);L.data.energy=6+12*ease(k*1.5)+3*sin(T*9);c(k,T)
    return u
def blank_():
    shop(.8,False);p=one_(4,(0,-.35,0),0);Q=[word('?',(x,-.35,z),.34,mat('sgnl',(1,.70,.25),.5,emit=3.2)) for x,z in((-.52,1.72),(0,2.02),(.52,1.72))];c=S3(((.2,-2.9,1.5),(0,-.3,1.5)),((0,-2.2,1.5),(0,-.3,1.55)),28,focus=at(p))
    def u(k,t,T): p.pose((.3,.1),(1.9,-.45),head=(0,.16*sin(T*3),0));p.face('neutral',0,p.idle(T),'open');p.look(sin(T*3),.6);[setattr(o,'scale',(max(.001,back((t-.18*i)/.25)),)*3) for i,o in enumerate(Q)];c(k,T)
    return u
# ------------------------------------------------------------------ 2 3
def sneak():
    daystreet();g=gregg((0,0,0));sneaks(g);light((-1.6,-2.4,2.0),(0,0,.8),60,.5,(1,.84,.60));light((0,-.9,.25),(0,0,.1),12,.2,(.2,.9,1));c=S3(((.7,-1.9,.42),(0,-.05,.20)),((-.3,-3.6,1.0),(0,0,1.15)),27,focus=at(g),f=3.)
    def u(k,t,T): a=T*9;g.pose((.5+.4*sin(a),.3),(.5-.4*sin(a),.3),.45*max(0,sin(a)),.45*max(0,-sin(a)),z=.05*abs(sin(a)));g.face('joy',.3,1,'happy' if k>.7 else 'open');c(ease((k-.25)*1.6),T)
    return u
def chairg():
    room();kl(0,0,.5);g=gregg((-.62,-.1,0),.9);sneaks(g);ch=chair3(.55,.05,-.3);Q=word('?',(-.62,-.1,2.0),.36,mat('sgnl',(1,.70,.25),.5,emit=3.2));w=tw(2,11,'chairg');c=S3(((.5,-4.2,1.35),(0,0,1.05)),((.15,-3.3,1.3),(0,0,1.1)),27,focus=at(g),f=2.6)
    def u(k,t,T): p=max(0,sin(T*6));g.pose((.1,.1),(1.25+.25*p,-.1),head=(.18,.16*sin(T*2.5),0),lean=(.10*p,0,0));g.face('shock' if t>w else 'neutral',0,1,'open');g.look(.5,-.5);ch.rotation_euler[2]=-.3+.05*p;Q.scale=(max(.001,back((t-w)/.25)),)*3;c(k,T)
    return u
def tableq():
    room();kl(0,0,.6);g=gregg((-.42,.0,-.0),.62);sneaks(g);chair3(.34,-.55,2.5,1.);pz((.34,-.55,.47),.60);c=S3(((-.5,-3.5,1.15),(0,-.2,.85)),((.0,-2.7,1.1),(0,-.2,.92)),27,focus=at(g),f=2.6)
    def u(k,t,T): g.sit((1.0,-.1),(1.0+.2*sin(T*10),.1),(.06,0,.08*sin(T*6)));say(g,'G',T,'angry','open');g.look(.2,-.1);c(k,T)
    return u
# ------------------------------------------------------------------ 4 5
def prof(loc,rz=0): return one_(4,loc,rz,glasses=True,tie=(.75,.08,.08),top=(.90,.90,.92),hair=(.35,.33,.32))
def tcar():
    s=daystreet();o=put(s.CM[0],.55,1.2,0,.55,1.05);o.scale=(1.1,1.1,.80);p=prof((-.85,-.35,0),.2);light((-1.6,-2.8,2.4),(0,0,1.),110,.7,(1,.84,.60));c=S3(((1.3,-4.9,.9),(.1,.5,.95)),((-.3,-4.2,1.1),(0,.4,1.1)),25,focus=at(p),f=3.5)
    def u(k,t,T): p.pose((.2,.1),(.5,2.1+.2*sin(T*8)),head=(-.08,.10*sin(T*5),0),z=.05*abs(sin(T*7)));p.face('joy',.3,1,'open');o.location.y=1.2+2.2*(1-back(t/.5));c(ease(k),T)
    return u
def klass(t1,z=1.92,s=.40):
    room((.50,.40,.24),pics=False);box((.25,1.26,2.02),(2.5,.06,1.35),mat('sbdw',(.55,.34,.18),.6),None,.02);box((.25,1.22,2.02),(2.34,.03,1.19),mat('vbb',(.03,.11,.07),.9),None,0);word(t1,(.25,1.19,z),s,mat('chk',(.95,.95,.90),.8,emit=.5));kl(0,0,.7)
def tmath():
    klass('2 + 2 = FISH');p=prof((-.72,.25,0),.25);w=tw(4,8,'tmath');c=S3(((.3,-3.9,1.5),(0,.5,1.55)),((.05,-3.2,1.6),(.05,.6,1.68)),27,focus=at(p),f=3.)
    def u(k,t,T): p.pose((.1,.1),(.5,2.2+.1*sin(T*9)),head=(0,.08*sin(T*5),0));p.face('joy',.3*abs(sin(T*7)),1,'open' if t<w else 'happy');c(ease(k),T)
    return u
def bestday():
    klass('NO MATH',2.40,.34);P_=[hero((-.55,-.3,0),.1),gregg((.55,-.3,0),-.1),one_(2,(-1.5,.3,0),.2),rosa3((1.5,.3,0),-.2)];F=confetti(70,2,(0,-.2,0),2.2);c=S3(((-.3,-4.0,1.1),(0,0,1.4)),((.1,-3.3,1.1),(0,0,1.45)),26,focus=at(P_[0]),f=3.)
    def u(k,t,T):
        try: F(T)
        except TypeError: pass
        for i,p in enumerate(P_): p.pose((.3,2.5+.2*sin(T*9+i)),(.3,2.5-.2*sin(T*9+i)),z=.16*abs(sin(T*7+i)));p.face('joy',.5,1,'happy' if i%2 else 'open')
        c(k,T)
    return u
def nevers():
    daystreet();h=hero((0,0,0));light((-1.6,-2.2,2.4),(0,0,1.4),45,.5,(1,.82,.55));w=tw(5,7,'nevers');c=S3(((-.5,-3.0,1.4),(0,0,1.4)),((.1,-2.1,1.5),(0,0,1.5)),27,focus=at(h))
    def u(k,t,T): a=ease(t*3);h.pose((.9*a,.3),(.9*a,.3),lean=(0,0,.1*sin(T*3)),head=(-.05,.12*sin(T*4),0));h.face('happy' if t>w else 'neutral',0,h.idle(T),'open');h.look(.5*sin(T*2),0);c(k,T)
    return u
def thoughtj():
    shop(.16,False);e,X,L=bigj((0,.55,1.02),2.3,10,kids=False,tag=False);q=emp((0,-.150,.06),e);box((0,0,0),(.20,.010,.075),mat('vilt',(.90,.82,.62),.9),q,0);word('C',(-.072,-.007,0),.046,mat('ktx',INK),q,ext=.001);word('APTAIN',(.022,-.007,0),.046,mat('ktx'),q,ext=.001);rr=random.Random(3);[sph((rr.uniform(-.045,.10),-.010,rr.uniform(-.034,.034)),(rr.uniform(.012,.030),.004,rr.uniform(.008,.016)),mat('dstj',(.30,.24,.17),1.),q,seg=10) for _ in range(34)];c=S3(((-.5,-1.9,1.6),(0,.5,1.5)),((.02,-.9,1.35),(0,.5,1.38)),29,focus=(0,.2,1.4),f=1.8)
    def u(k,t,T): L.data.energy=9+5*sin(T*5);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 6 7 8
def weird_():
    room();kl(0,0,.6);h=hero((0,0,0),.1);c=S3(((.5,-2.7,1.45),(0,0,1.5)),((.1,-1.9,1.5),(0,0,1.55)),28,focus=at(h))
    def u(k,t,T): h.pose((.1,.1),(1.85,-.5),head=(.02,.14,.1*sin(T*2)));h.face('neutral',0,h.idle(T),'open');h.look(.9*sin(T*2.4),.5);c(k,T)
    return u
def dinner():
    h,l,m,g=P_=din();c=S3(((-.9,-4.1,1.75),(0,0,1.35)),((.25,-3.1,1.6),(.15,0,1.42)),26,focus=at(g),f=3.)
    def u(k,t,T):
        for i,p in enumerate((l,m)): eat(p,T,i*2)
        eat(g,T*1.5,1);h.pose((.8,-.1),(.8,-.1),head=(0,0,.45*ease(t*2)));h.face('neutral',0,h.idle(T),'open');h.look(.9,0);c(ease(k),T)
    return u
def evday():
    """three days, one place: only the plates grow"""
    h,l,m,g=P_=din();pl=mat('vilpl');S_=[cyl((.72,-.72,Z+.80+.035*i),.16,.022,pl,None,v=24) for i in range(16)];a,b=tw(6,12,'evday'),tw(6,13,'evday');N_=[word('DAY %s'%d,(.40,-.45,Z+1.90),.22,mat('sgnl',(1,.70,.25),.5,emit=3.2)) for d in('1','100','700')];c=S3(((.5,-3.1,1.65),(.36,0,1.5)),((.42,-2.9,1.65),(.36,0,1.5)),28,focus=at(g),f=3.);l_=[o for o in lib.S.collection.objects if o.type=='LIGHT'];E_=[o.data.color[:] for o in l_]
    def u(k,t,T):
        d=(t>a)+(t>b);[setattr(o,'hide_render',i>=(1,7,16)[d]) for i,o in enumerate(S_)];[setattr(o,'hide_render',i!=d) for i,o in enumerate(N_)];[setattr(o.data,'color',mix(e,((1,.9,.7),(.7,.8,1),(1,.6,.4))[d],.5)) for o,e in zip(l_,E_)]
        for i,p in enumerate((l,m)): eat(p,T,i*2+d)
        eat(g,T*1.6,d*2);h.pose((.5+.4*d,-.1),(.8,-.1),head=(.1*d,0,.5));h.face('neutral',0,1,'open');h.look(.9,0);c(k,T)
    return u
def brush():
    WL[0]=1;air(None,0);world((.20,.26,.34),.7);ti=mat('vilti',(.42,.74,.76),.35);gr=mat('vilw',(.95,.95,.92),.5);box((0,1.3,2),(6,.1,4),ti,None,0);[box((0,1.245,.35+.42*i),(6,.01,.016),gr,None,0) for i in range(9)];[box((-2.8+.42*i,1.245,2),(.016,.01,4),gr,None,0) for i in range(15)];box((0,.80,.92),(2.6,.85,.12),gr,None,.04)
    light((-1.3,-1.8,2.8),(0,.7,1.2),90,.6,(1,.84,.62));light((1.8,-.8,2.2),(0,.7,1.1),30,.5,COLD_);box((0,1.22,2.05),(1.9,.05,.9),mat('sbdw',(.55,.34,.18),.6),None,.02);box((0,1.19,2.05),(1.76,.02,.76),mat('mirr',(.75,.85,.92),.04,1),None,0)
    box((0,.86,.43),(2.45,.72,.86),mat('sbdw',(.55,.34,.18),.6),None,.02);[box((d*.60,.49,.45),(1.05,.03,.70),mat('sbdq',(.62,.40,.22),.6),None,.02) for d in(-1,1)]
    G=None;box((0,-1,-.05),(7,5,.1),gr,None,0)
    for i,(n,c_) in enumerate((('MOM',(.75,.15,.25)),('LILY',(.20,.45,.80)),('ME',(1,.60,.05)),('GREG',(.12,.60,.25)))):
        e=emp((-.69+.44*i,.55,.98));cyl((0,0,.13),.135,.26,mat('vilc%d'%i,c_,.4),e,v=26,bev=.02);word(n,(0,-.145,.11),.10,mat('chk',(.95,.95,.90),.8,emit=.5),e,ext=.002);b=emp((.02,0,.1),e,(.05,.22,0));box((0,0,.22),(.035,.03,.46),mat('vilc%d'%i),b,.01);box((-.04,0,.42),(.07,.04,.10),gr,b,.01);G=e
    w=tw(7,3,'brush');c=S3(((-.6,-1.7,1.55),(-.35,.6,1.25)),((.50,-.75,1.40),(.55,.6,1.20)),30,focus=(.4,.45,1.15),f=2.6)
    def u(k,t,T): G.location.z=.98+.12*abs(sin(max(0,t-w)*9))*max(0,1-(t-w)*1.6)*(t>w);c(ease(k*1.5),T)
    return u
def photos():
    room(pics=False);Q=photo3(-1.5,2.0,0)+photo3(0,2.0,1)+photo3(1.5,2.0,2);light((0,-1.5,3.0),(0,1.3,2.),60,.6,(1,.84,.6));c=S3(((-1.9,-1.6,1.9),(-1.4,1.2,2.0)),((.9,-1.9,1.9),(.9,1.2,2.0)),28,f=0)
    def u(k,t,T): c(k,T)
    return u
def photo2():
    room(pics=False);photo3(0,2.0,1,1.3);light((0,-1.5,3.0),(0,1.3,2.),60,.6,(1,.84,.6));h=hero((-.72,.2,0),pi-.3);R_=tor((.44,1.10,1.93),.25,.014,mat('tred2',(1,.05,.03),.5,emit=1.8),None,(pi/2,0,0));w=tw(7,13,'photo2');c=S3(((.1,-2.2,1.8),(.0,1.2,1.95)),((.35,-1.0,1.9),(.30,1.2,1.97)),28,f=0)
    def u(k,t,T): h.pose(*CALM,head=(-.1,0,0));R_.scale=(max(.001,back((t-w)/.2)),)*3;c(ease(k*1.3),T)
    return u
def okay_():
    room();kl(0,0,.6);h=hero((-.1,0,0),-.2);g=gregg((.78,.5,0),-.15);s=pslice();s.parent=g.arm[1];s.location=(0,-.12,-.52);c=S3(((-.4,-2.7,1.45),(.15,0,1.5)),((-.1,-2.1,1.5),(.15,0,1.52)),27,focus=at(h),f=2.)
    def u(k,t,T): h.pose((.8,.35),(.8,.35),head=(0,.14,0));h.face('neutral',0,1,'open');h.look(.9,0);eat(g,T*1.4);c(k,T)
    return u
def pslice():
    e=emp();me=bpy.data.meshes.new('ps');me.from_pydata([(-.13,0,.14),(.13,0,.14),(0,0,-.18),(-.13,.03,.14),(.13,.03,.14),(0,.03,-.18)],[],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)]);w2._obj(me,mat('chs',(.98,.72,.20),.5),e,(0,0,0),(0,0,0));box((0,.015,.155),(.30,.06,.05),mat('cru',(.72,.40,.14),.8),e,.015);[cyl((x,-.005,z),.035,.012,mat('pep',(.70,.10,.05),.5),e,(pi/2,0,0),14) for x,z in((-.05,.07),(.05,.03),(0,-.07))];return e
def pizzag():
    room();kl(0,0,.7);g=gregg((0,0,0));B=[box((0,-.58,.62+.075*i),(.62,.62,.07),mat('vilbx',(.78,.60,.38),.9),None,.01,(0,0,.08*(-1)**i)) for i in range(5)];s=pslice();s.parent=g.f;c=S3(((.5,-3.0,1.3),(0,0,1.3)),((0,-1.9,1.5),(0,0,1.5)),28,focus=at(g),f=1.8)
    def u(k,t,T): b=abs(sin(T*9));g.pose((1.15,-.25),(1.15,-.25),head=(-.04+.06*b,.08*sin(T*5),0));g.face('joy',.5*b,1,'happy' if k>.5 else 'open');s.location=(0,-.06,-.25);s.rotation_euler=(0,pi+.1*sin(T*9),0);s.scale=(.8,)*3;c(ease(k),T)
    return u
# ------------------------------------------------------------------ 9 - 14
def toshop():
    d=front_();h=hero((-.2,-2.2,0),pi);w=tw(9,4,'toshop');c=S3(((1.0,-6.0,1.2),(0,0,1.55)),((.3,-4.2,1.5),(0,.6,1.6)),25,focus=(0,1,1.5),f=4.)
    def u(k,t,T): h.walk(T,1.3,.55);h.r.location.y=-2.2+1.9*k;d.rotation_euler[2]=-.9*ease((t-w)*2);c(ease(k),T)
    return u
def skate():
    shop();h=hero((-.1,-.6,0),.1);b=emp((0,-.28,.62),h.t,(0,0,0));box((0,0,0),(.95,.24,.05),mat('vilsk',(.10,.80,.90),.4),b,.02);[box((d*.53,0,.05),(.20,.24,.05),mat('vilsk'),b,.02,(0,-d*.5,0)) for d in(-1,1)];[cyl((x,y,-.09),.06,.05,mat('vilwh',(1,.85,.2),.5),b,(pi/2,0,0),16) for x in(-.30,.30) for y in(-.09,.09)];b.location=(0,-.40,.20);b.rotation_euler=(-1.2,0,0);c=S3(((.5,-3.3,1.3),(0,-.4,1.25)),((.1,-2.5,1.35),(0,-.4,1.32)),27,focus=at(h))
    def u(k,t,T): h.pose((.95,.05),(.95,.05),z=.04*abs(sin(T*7)),head=(0,.08*sin(T*5),0));h.face('joy',.2,1,'open');h.look(0,-.4);c(k,T)
    return u
def _fin(a,b,l=28,k=.55,f=1.5,s=1.):
    q=shop(k);light((.9,-.2,.9),(.55,1.1,1.5),16,.3,GLOW);return q,S3(a,b,l,focus=at(q),f=f)
def again():
    q,c=_fin(((.1,-1.6,1.55),(.5,1.2,1.50)),((.4,-.75,1.55),(.55,1.2,1.53)))
    def u(k,t,T): q.pose((.9,.1),(.9,.1),head=(.06-.06*ease(t*3),0,-.2+.2*ease(t*2.5)));say(q,'F',T,'neutral','open');q.look(-.2,0);c(ease(k),T)
    return u
def againq():
    shop(.7,False);h=hero((0,-.6,0));c=S3(((.2,-3.0,1.45),(0,-.6,1.45)),((0,-2.1,1.5),(0,-.6,1.53)),28,focus=at(h))
    def u(k,t,T): h.pose((.7,.45),(.7,.45),head=(0,.10*sin(T*5),.15*sin(T*3)));h.face('shock',0,1,'open',1.05);c(ease(k*1.3),T)
    return u
def _big(k=.5,x=0,kids=True,lt=22,desk=True):
    """the big jar on its own shelf in the middle of the wall"""
    shop(k,False,True,desk=desk);e,X,L=bigj((x,1.66,1.20),2.5,lt,kids);return e,X,L
def sawit():
    _big(.5);h=hero((-.1,-.5,0),.0);light((.2,-1.9,1.1),(0,-.5,1.5),26,.3,GLOW);c=S3(((-.2,-2.7,1.5),(-.1,-.5,1.5)),((-.05,-1.85,1.55),(-.1,-.5,1.55)),28,focus=at(h))
    def u(k,t,T): h.pose(*CALM,head=(-.06,0,.30*(1-ease(t*3))));h.face('shock',0,1,'open',1.08);c(ease(k),T);h.look(0,.3)
    return u
def bigjar():
    e,X,L=_big(.6);c=S3(((.9,-3.4,1.2),(0,1.6,1.75)),((.1,-1.2,1.5),(0,1.6,1.72)),27,focus=(0,1.3,1.6),f=3.)
    def u(k,t,T): play(X,T);L.data.energy=20+6*sin(T*5);c(ease(k),T)
    return u
def mytag():
    e,X,L=_big(.6,lt=14);light((0,-.4,1.1),(0,1.3,1.3),9,.3,(1,.82,.6));c=S3(((.25,-.1,1.52),(0,1.3,1.42)),((.02,.42,1.36),(0,1.3,1.30)),30,focus=(0,1.28,1.3),f=2.)
    def u(k,t,T): play(X,T);c(ease(k),T)
    return u
def whatsell():
    shop(.55,False);h=hero((0,-.6,0),-.15);light((.8,-2.2,1.0),(0,-.6,1.5),14,.3,GLOW);c=S3(((.2,-2.3,1.5),(0,-.6,1.53)),((.05,-1.9,1.54),(0,-.6,1.56)),28,focus=at(h),f=1.3)
    def u(k,t,T): h.pose(*CALM,head=(.03,0,0));say(h,'K',T,'shock','open');h.look(-.2,.2);c(k,T)
    return u
def expens():
    q,c=_fin(((.9,-.5,1.40),(.55,1.2,1.50)),((.65,-.15,1.46),(.55,1.2,1.53)),k=.42)
    def u(k,t,T): q.pose((.9,.0),(.9,.0),head=(.12,0,0));say(q,'F',T,'sad','open');q.look(-.1,0);c(k,T)
    return u
# ------------------------------------------------------------------ 15 16
def sickr(aw=False):
    lilyroom(.28 if not aw else .9);[bpy.data.objects.remove(o) for o in list(lib.S.collection.objects) if o.type=='MESH' and o.data.materials and o.data.materials[0].name.split('.')[0] in('sbdw','clob','clow')];bl=bed(0,.25,1.55);l=lily((0,.42,.28),0);h=hero((-1.02,-.30,0),1.15);light((1.5,-2.0,2.4),(0,0,1.2),70 if not aw else 30,.5,COLD_);light((-.9,-1.6,1.9),(0,.3,1.2),26 if not aw else 90,.3,GLOW);return l,h
def sick_():
    l,h=sickr();m=mama((1.02,-.25,0),-1.05);th=emp((.05,-.03,-.11),l.f,(1.2,.3,0));cyl((0,0,.10),.014,.20,mat('vilw2',(.95,.95,.97),.3),th,v=10);sph((0,0,.20),.020,mat('vilred',(.85,.05,.03),.35),th,seg=10);c=S3(((.3,-4.1,1.7),(0,.1,1.15)),((.05,-2.9,1.6),(0,.2,1.2)),27,focus=at(l),f=2.4)
    def u(k,t,T): l.pose((.5,.3),(.5,.3),head=(-.10,.14,0));l.face('sad',0,1,'shut');h.pose((.9,-.1),(.9,-.1),head=(.15,0,0));h.face('cry',0,1,'open');h.tear(T,.9);m.pose((.8,-.2),(.8,-.2),head=(.2,0,0));m.face('cry',0,1,'shut');m.tear(T+.3,.8);c(k,T)
    return u
def medic():
    q=shop(.5);e=emp((-.05,.50,1.03));g=mat('jgl',(.75,.88,.95),.06,alpha=.16);cyl((0,0,.17),.10,.32,g,e,v=24,bev=.03);cyl((0,0,.13),.082,.22,mat('jcx3',CO[3],.5,emit=1.5),e,v=24,bev=.02);cyl((0,0,.37),.05,.09,mat('sbdw',(.55,.34,.18),.6),e,v=16);p=emp((.52,.36,1.16),None,(-.1,0,0));box((0,0,0),(.66,.02,.34),mat('vilt',(.90,.82,.62),.9),p,0);word('1 BIG',(0,-.015,.07),.11,mat('ktx',INK),p,ext=.002);word('MEMORY',(0,-.015,-.08),.11,mat('ktx'),p,ext=.002);h=hero((-.95,-.45,0),pi-.75);light((-.05,-.1,1.5),(0,.5,1.1),8,.2,CO[3]);c=S3(((.9,-2.5,1.6),(.1,.6,1.3)),((.35,-1.3,1.5),(.18,.5,1.28)),28,focus=(.1,.45,1.2),f=3.)
    def u(k,t,T): q.pose((1.0,-.1),(1.0,.1),head=(.1,0,0));q.face('sad',0,1,'open');q.look(-.6,0);h.pose(*CALM);c(ease(k),T)
    return u
def paid_():
    shop(.35,False);h=hero((0,-.5,0));s=dust_((0,-.80,1.66),(.9,-1.5,1.9),44,r=.018);light((.5,-1.5,2.0),(0,-.5,1.5),34,.2,GLOW);c=S3(((-.25,-2.5,1.5),(0,-.5,1.52)),((-.1,-1.8,1.55),(.02,-.5,1.56)),28,focus=at(h),f=1.4)
    def u(k,t,T): s(T);h.pose(*CALM,head=(-.08,.03*sin(T*20),0));h.face('cry',0,1,'shut');h.tear(T,1);c(k,T)
    return u
def wokeup():
    l,h=sickr(True);M=Motes((0,-.3,1.5),(3,1.4,2),50);c=S3(((-.2,-3.4,1.6),(-.2,.1,1.2)),((-.1,-2.5,1.6),(-.15,.2,1.28)),27,focus=at(l),f=2.6)
    def u(k,t,T): M(T);e=back(t/.4);l.pose((.3,.3+2.0*e),(.3,.3+2.0*e+.2*sin(T*9)),z=.05*abs(sin(T*7)),head=(0,.08*sin(T*5),0));l.face('joy',.4,1,'open' if t>.12 else 'shut');h.pose((.6,1.6*e),(.6,1.6*e),z=.10*abs(sin(T*8)));h.face('joy',.4,1,'happy');h.tear(T,.5);c(k,T)
    return u
# ------------------------------------------------------------------ 17 18 19
def intoj():
    e,X,L=_big(.35,lt=10,desk=False);h=hero((.0,.55,0),pi);light((0,1.0,2.4),(0,.6,1.6),14,.2,GLOW);c=S3(((-1.3,-1.6,1.9),(0,1.2,1.7)),((-.62,-.55,1.85),(.05,1.5,1.66)),27,focus=(0,1.5,1.6),f=2.4);h.r.location.x=.45
    def u(k,t,T): play(X,T);h.pose(*CALM,head=(.05,0,.35));c(ease(k),T)
    return u
def boysj():
    e,X,L=_big(.35,lt=12);light((0,.3,1.9),(0,1.6,1.6),16,.2,(1,.84,.6));c=S3(((.35,.1,1.75),(0,1.6,1.66)),((.0,.62,1.66),(0,1.6,1.62)),30,focus=(0,1.5,1.6),f=2.6)
    def u(k,t,T): play(X,T);c(ease(k),T)
    return u
def broom():
    room((.42,.30,.16),.8,False);return warmair()
def sroom():
    M=broom();bed(0,.25,1.75,(.75,.30,.10));a,g=kids(-.38,.38,.30,.38);c=S3(((.4,-3.6,1.7),(0,.1,1.1)),((.1,-2.9,1.6),(0,.1,1.15)),27,focus=at(a),f=3.)
    def u(k,t,T):
        M(T)
        for i,p in enumerate((a,g)): b=abs(sin(T*6+i*1.5));p.pose((.3,1.9+.4*b),(.3,1.9+.4*b),z=.50*b,head=(0,.1*sin(T*5+i),0));p.face('joy',.5,1,'open' if i else 'happy')
        c(k,T)
    return u
def sjokes():
    M=broom();a,g=kids(-.42,.42,-.1,0,.80,.35,-.35);c=S3(((-.3,-3.1,1.1),(0,0,.95)),((0,-2.5,1.1),(0,0,1.0)),27,focus=at(a),f=3.)
    def u(k,t,T): M(T);play((a,g),T);c(k,T)
    return u
def smom():
    M=broom();m=mama((0,.25,0),0);a,g=kids(-.40,.40,-.18,0,.70,.25,-.25);c=S3(((.3,-3.2,1.3),(0,0,1.15)),((.05,-2.5,1.35),(0,0,1.22)),27,focus=at(m),f=3.)
    def u(k,t,T):
        M(T);m.pose((.75,.35),(.75,.35),head=(.18,.06*sin(T*3),0));m.face('joy',0,1,'shut')
        for i,p in enumerate((a,g)): p.pose((.3,.2),(.3,.2),head=(0,(.14,-.14)[i],0));p.face('joy',0,1,'happy')
        c(k,T)
    return u
def _kid(who,mood):
    M=broom();p=who((0,0,0));p.r.scale=(.75,)*3;light((-.9,-1.6,1.6),(0,0,1.1),22,.3,(1,.78,.5));c=S3(((.25,-2.2,1.15),(0,0,1.08)),((.0,-1.45,1.15),(0,0,1.13)),28,focus=at(p),f=1.8)
    def u(k,t,T): M(T);p.pose((.15,.2),(.4,2.2+.3*sin(T*9)),head=(0,.08*sin(T*4),0));p.face('joy',mood*abs(sin(T*6)),1,'open');c(ease(k),T)
    return u
def oneme(): return _kid(hero,.3)
def other():
    M=broom();p=gregg((0,0,0),pi);p.r.scale=(.75,)*3;light((-.9,-1.6,1.6),(0,0,1.1),22,.3,(1,.78,.5));w=tw(18,8,'other');c=S3(((-.25,-2.5,1.15),(0,0,1.08)),((.0,-1.35,1.15),(0,0,1.13)),28,focus=at(p),f=1.8)
    def u(k,t,T): M(T);e=ease((t-w+.55)/.5);p.r.rotation_euler[2]=pi*(1-e);p.pose((.15,.2),(.15,.2),z=.06*sin(pi*e));p.face('joy',0,1,'open');c(ease(k),T)
    return u
def notfr():
    shop(.35,False);h=hero((0,-.6,0));light((.1,-2.0,1.0),(0,-.6,1.5),22,.3,GLOW);c=S3(((-.3,-2.5,1.5),(0,-.6,1.5)),((-.1,-1.9,1.53),(0,-.6,1.54)),28,focus=at(h),f=1.3)
    def u(k,t,T): h.pose((1.9,-.45),(1.9,-.45),head=(.05,.05*sin(T*3),0));h.face('shock',0,1,'open',1.06);h.tear(T,.5);c(k,T)
    return u
def brother():
    """the photo again, and this time it is clear"""
    room((.14,.16,.22),.35,False);photo3(0,2.0,0,1.3);light((.1,-.8,2.6),(.0,1.3,2.0),40,.3,(1,.80,.5));w=tw(19,8,'brother');c=S3(((0,-1.5,2.0),(0,1.2,2.0)),((.05,-.75,2.0),(.05,1.2,1.97)),28,f=0);Q=[o for o in lib.S.collection.objects if o.type=='LIGHT']
    def u(k,t,T): c(ease(k),T)
    return u
# ------------------------------------------------------------------ 20 21 22
def allknew():
    room((.16,.24,.30),.7);P_=[mama((-.80,.2,0),.2),gregg((0,0,0)),lily((.78,.1,0),-.2)];c=S3(((0,-3.9,1.4),(0,0,1.35)),((0,-3.2,1.4),(0,0,1.4)),27,focus=at(P_[1]),f=3.)
    def u(k,t,T):
        for i,p in enumerate(P_): p.pose(*CALM,head=(.12,0,(.15,0,-.15)[i]));p.face('sad',0,p.idle(T+i),'open');p.look(0,-.2)
        c(k,T)
    return u
def dinner2():
    h,l,m,g=P_=din();dimhome(.62);light((.36,-1.8,2.3),(.36,.2,1.5),36,.3,(1,.78,.5));c=S3(((-1.0,-3.6,1.7),(.05,0,1.42)),((.1,-2.7,1.6),(.2,0,1.48)),27,focus=at(g),f=2.2)
    def u(k,t,T): eat(h,T,0);eat(l,T,2);m.pose((.8,-.1),(.8,-.1),head=(.05,0,.4));m.face('sad',0,1,'open');m.look(-.8,0);g.pose((.8,-.1),(.8,-.1),head=(.05,0,-.45));g.face('sad',0,g.idle(T),'open');g.look(-.8,0);c(k,T)
    return u
def smiles():
    h,l,m,g=P_=din();dimhome(.5);light((.1,-1.8,2.1),(.36,.2,1.5),36,.3,(1,.78,.5));c=S3(((.2,-1.9,1.62),(.36,.1,1.58)),((.3,-1.45,1.62),(.36,.1,1.62)),28,focus=at(g),f=1.6)
    def u(k,t,T): eat(h,T);g.pose((.8,-.1),(.8,-.1),head=(.04,.08*ease(t*2),-.25));g.face('happy',0,1,'open');g.tear(T,.55*ease(t*2));g.look(-.5,0);c(k,T)
    return u
def openit():
    q=shop(.4);e,X,L=bigj((-.22,.52,1.03),1.9,14);h=hero((-.95,-.10,0),1.5);w=tw(21,2,'openit');c=S3(((.5,-3.0,1.65),(-.05,.6,1.42)),((.25,-2.1,1.6),(.08,.7,1.45)),28,focus=at(q),f=2.8)
    def u(k,t,T): play(X,T);q.pose((1.2,-.1),(.9,.1),head=(.05,0,-.15));say(q,'F',T,'neutral','open');q.look(-.4,0);h.pose((1.1,-.1),(1.1,-.1));c(k,T)
    return u
def gone_():
    """the light of the sick room goes out"""
    l,h=sickr(True);bpy.data.objects.remove(h.r) if 0 else setattr(h.r,'location',(-9,0,0));D_=Dim(.10);w=tw(21,12,'gone_');c=S3(((.2,-3.0,1.6),(0,.2,1.25)),((.0,-1.9,1.6),(0,.3,1.32)),28,focus=at(l),f=2.)
    def u(k,t,T): q=ease((t-w+.25)/.35);D_(1-q);l.pose((.4,.3),(.4,.3),head=(.16*q,.15*q,0));l.face('happy' if q<.3 else 'sad',0,1,'open' if q<.6 else 'shut');c(ease(k),T)
    return u
def dancing():
    daystreet();l=lily((0,0,0));g=mat('sbdk',(.16,.09,.05),.9);[box((x,-2.35,1.4),(.09,.08,2.6),g,None,0) for x in(-.75,.75)];[box((0,-2.35,z),(1.6,.08,.09),g,None,0) for z in(.45,2.35)];light((-1.6,-2.0,2.6),(0,0,1.2),55,.5,(1,.84,.60));M=Motes((0,-.3,1.4),(2.6,1.2,2),40);c=S3(((.35,-4.6,1.4),(0,0,1.25)),((.05,-3.7,1.4),(0,0,1.28)),29,focus=at(l),f=2.4)
    def u(k,t,T): M(T);l.r.rotation_euler[2]=-1.2+t*5.2;l.r.location.x=.25*sin(T*2);l.pose((.2,1.9+.2*sin(T*6)),(.2,1.9-.2*sin(T*6)),.5*max(0,sin(T*8)),0,z=.10*abs(sin(T*6)),head=(-.1,0,0));l.face('joy',.3,1,'happy');c(k,T)
    return u
def putback():
    e,X,L=_big(.4,lt=14,desk=False);h=hero((-.55,.72,0),pi-.75);w=tw(22,9,'putback');y=.95;light((-1.4,-1.0,2.2),(-.3,.8,1.5),30,.3,GLOW);c=S3(((1.25,-1.9,1.6),(-.05,1.1,1.5)),((.85,-1.1,1.6),(-.05,1.1,1.55)),27,focus=(-.3,.9,1.5),f=3.)
    def u(k,t,T): q=ease((t-w+.7)/.6);e.location=(lerp(-.15,0,q),lerp(1.02,1.66,q),1.20+.10*sin(pi*q)-.10*(1-q));play(X,T);v=.02*sin(T*33)*(1-q);h.pose((1.35-.2*q+v,-.1),(1.35-.2*q-v,-.1),head=(.08,0,-.35));h.face('cry',0,1,'open');h.tear(T,1);c(k,T)
    return u
# ------------------------------------------------------------------ 23 - 27
def waiting():
    d=front_();g=gregg((.75,-.2,0),.35);h=hero((-.45,.55,0),0);d.rotation_euler[2]=-1.0;c=S3(((-1.1,-5.0,1.4),(0,0,1.4)),((-.3,-4.1,1.4),(.05,0,1.4)),26,focus=at(g),f=3.5)
    def u(k,t,T): g.pose((.15,.1),(.3,1.9*ease(t*2)+.2*sin(T*8)),head=(0,.05*sin(T*3),.35));g.face('happy',0,g.idle(T),'open');g.look(-.5,0);h.pose(*CALM,head=(.12,0,0));h.face('sad',0,1,'open');h.r.location.y=.55-.6*ease(k);c(k,T)
    return u
def yougood():
    front_();g=gregg((0,-.3,0),-.1);sneaks(g);light((-.9,-2.0,2.0),(0,-.3,1.5),26,.3,(1,.80,.5));c=S3(((-.3,-2.5,1.5),(0,-.3,1.48)),((-.1,-1.8,1.5),(0,-.3,1.52)),28,focus=at(g),f=1.4)
    def u(k,t,T): g.pose((.15,.1),(.15,.1),head=(0,.14*ease(t*2),0));say(g,'G',T,'happy','open');g.look(-.3,0);c(k,T)
    return u
def _me(d0,d1,x=.0):
    front_();h=hero((0,-.3,0),.1);light((.9,-2.0,2.0),(0,-.3,1.5),26,.3,(1,.80,.5));return h,S3(((.25,-d0,1.5),(0,-.3,1.5)),((.08,-d1,1.52),(0,-.3,1.55)),28,focus=at(h),f=1.3)
def broc():
    h,c=_me(1.9,1.6)
    def u(k,t,T): h.pose(*CALM);h.face('shock',0,1,'open',1.08);c(k,T)
    return u
def flashb():
    """every time he said it: kitchen, class, street"""
    a,b,d=tw(25,3,'flashb'),tw(25,4,'flashb'),tw(25,6,'flashb');room((.35,.30,.18),.9);g=gregg((0,0,0));kl(0,0,.6);W_=[word('BRO',(x,.5,z),s,mat('sgnl',(1,.70,.25),.5,emit=3.2)) for x,z,s in((-.85,1.95,.34),(.85,2.15,.42),(0,2.45,.55))];c=S3(((.2,-2.9,1.5),(0,0,1.6)),((0,-2.5,1.5),(0,0,1.65)),27,focus=at(g),f=3.)
    def u(k,t,T):
        j=(t>a)+(t>b)+(t>d);[setattr(o,'scale',(max(.001,back((t-q)/.2)),)*3) for o,q in zip(W_,(a,b,d))];g.r.rotation_euler[2]=(.4,-.4,.3,0)[j];g.pose(((.2,2.3),(1.2,0),(.3,.9),(.3,2.4))[j],((.2,.2),(.3,.9),(1.3,0),(.3,2.4))[j],z=.05*abs(sin(T*9)),head=(0,(.1,-.1,.1,0)[j],0));g.face('joy',.6*abs(sin(T*12)),1,('open','happy')[j%2]);c(k,T)
    return u
def gotit():
    h,c=_me(1.9,1.5)
    def u(k,t,T): h.pose(*CALM,head=(.14,0,0));h.face('cry',0,1,'open' if k<.6 else 'shut');h.tear(T,1);h.look(0,-.5);c(k,T)
    return u
def two(a,b,l=28,f=1.8):
    front_();h=hero((-.50,-.3,0),.75);g=gregg((.50,-.3,0),-.75);light((0,-2.3,2.2),(0,-.3,1.4),40,.4,(1,.80,.5));return h,g,S3(a,b,l,focus=at(h),f=f)
def yeah_():
    h,g,c=two(((.3,-3.4,1.45),(0,-.3,1.4)),((.1,-2.9,1.45),(0,-.3,1.42)),27,2.6)
    def u(k,t,T): h.pose((.1,.1),(.9*ease(t*2),.0));say(h,'K',T,'happy','open');h.tear(T,.5);h.look(.5,0);g.pose(*CALM);g.face('happy',0,1,'open');g.look(-.5,0);c(k,T)
    return u
def brot2():
    h,g,c=two(((.9,-1.9,1.5),(-.4,-.3,1.5)),((.75,-1.6,1.52),(-.42,-.3,1.52)),28,1.5);g.r.location=(-9,0,0)
    def u(k,t,T): h.pose((.1,.1),(.9,0),head=(0,.08,0));say(h,'K',T,'happy','open');h.tear(T,.8);h.look(.5,0);c(k,T)
    return u
def silent_():
    h,g,c=two(((-.9,-2.2,1.5),(.4,-.3,1.5)),((-.55,-1.65,1.52),(.45,-.3,1.53)),28,1.4);h.r.location=(-9,0,0)
    def u(k,t,T): q=ease((k-.35)*2);g.pose(*CALM,head=(.08*q,0,0));g.face('shock' if k<.45 else 'cry',0,1,'open',1.08 if k<.45 else 1.);g.tear(T,q);g.look(-.5,0);c(k,T)
    return u
def cried():
    front_();h=hero((-.27,-.3,0),.95);g=gregg((.27,-.34,0),-.95);light((0,-2.6,2.2),(0,-.3,1.4),44,.4,(1,.80,.5));c=S3(((.5,-3.3,1.4),(0,-.3,1.35)),((-.1,-2.2,1.45),(0,-.3,1.45)),27,focus=at(h),f=2.2)
    def u(k,t,T): s=.02*sin(T*17);h.pose((1.3,-.35),(1.3,.0),head=(.05,.10,0));g.pose((1.3,.0),(1.3,-.35),head=(.12,-.10+s,0));h.face('cry',0,1,'shut');h.tear(T,.8);g.face('cry',0,1,'shut');g.tear(T+.3,1);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 28
def walkh():
    s=night(0);h=hero((-.36,-.5,0),pi);g=gregg((.36,-.5,0),pi);sneaks(g);light((-1.5,-3.2,2.6),(0,0,1.2),70,.5,(1,.78,.50));c=S3(((.3,-3.9,1.5),(0,3,1.7)),((0,-4.4,2.4),(0,8,2.9)),25,focus=at(h),f=4.)
    def u(k,t,T):
        for i,p in enumerate((h,g)): p.walk(T,1.1,.4);p.r.location.y=-.5+.9*t
        h.arm[0].rotation_euler=(.25,1.30,0);g.arm[1].rotation_euler=(.25,-1.30,0);h.h.rotation_euler=(0,0,-.3);g.h.rotation_euler=(0,0,.3);c(ease(k),T)
    return u
def lastj():
    e,X,L=_big(.22,lt=16);light((0,.3,1.9),(0,1.6,1.6),9,.2,(1,.84,.6));w=tw(28,7,'lastj');c=S3(((.5,-1.9,1.7),(0,1.6,1.7)),((.0,-.05,1.66),(0,1.6,1.60)),29,focus=(0,1.5,1.6),f=2.8)
    def u(k,t,T):
        L.data.energy=14+6*sin(T*5)
        if t<w: play(X,T)
        else:
            for i,p in enumerate(X): p.pose((.1,.1),(2.5+.25*sin(T*9+i),-.05),head=(0,0,(.25,-.25)[i]));p.face('joy',0,1,'open')
        c(ease(k*1.1),T)
    return u
def _wrap(f):
    def g():
        WL[0]=0;w3.FOG[0]=None;u=f();finish(.5);return u
    g.__name__=f.__name__;return g
SH=[(a,b,'boysj' if c=='boys' else c) for a,b,c in SH]
for _s in SH: globals()[_s[2]]=_wrap(globals()[_s[2]])
