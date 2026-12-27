"""extra cast built on lib.Char: person(kind, loc, rz, mood)"""
from lib import *
HAIR=lambda:mat('hair',(.018,.01,.007),.5)
def moustache(H,m,k=1.):
    for d in(-1,1): tube([(.012*d,-.335,.222),(.06*d*k,-.335,.225),(.115*d*k,-.30,.205),(.15*d*k,-.265,.235)],.021,m,H)
def hair(H,m,side=0):
    sph((0,.055,.45),(.362,.317,.32),m,H,seg=40)
    for i in range(6): sph((-.22+.09*i+side*.04,-.16,.655+.03*sin(i*.7)),(.10,.17,.07),m,H,rot=(.35,0,.35 if side>=0 else -.35))
def hat(H,m,band=None,kind='boater'):
    if kind=='boater': cyl((0,0,.60),.50,.035,m,H,bev=.01); cyl((0,0,.69),.335,.17,m,H,bev=.02); cyl((0,0,.64),.341,.06,band or m,H)
    if kind=='bowler': cyl((0,0,.585),.45,.03,m,H,bev=.01); sph((0,0,.60),(.35,.34,.25),m,H)
    if kind=='cap': sph((0,.03,.58),(.40,.38,.17),m,H); sph((0,-.28,.565),(.24,.17,.03),m,H)
    if kind=='beret': sph((.07,.02,.64),(.42,.38,.12),m,H,rot=(0,.18,0)); cyl((.07,.02,.77),.02,.06,m,H)
    if kind=='lady': cyl((0,0,.60),.58,.03,m,H,bev=.01); sph((0,0,.62),(.34,.33,.18),m,H); [sph((.2+.1*i,-.2+.12*i,.70+.03*(i%2)),.09,band or m,H,seg=16) for i in range(3)]
def skirt(c,m,r=.36,z0=.16): lathe([(r,z0),(r*.97,z0+.02),(.30,.62),(.29,.75)],m,c.body,sy=.86)
def person(kind,loc=(0,0,0),rz=0,mood='smirk',scale=1,seed=0):
    r=random.Random(seed); white=mat('white',(.9,.9,.9),.5); shoe=mat('shoe',(.03,.015,.01),.25)
    if kind in('per','smock','perjail'):
        su={'per':mat('pjack',(.20,.095,.035),.8),'smock':mat('smockm',(.80,.79,.74),.8),'perjail':mat('jailg',(.30,.33,.38),.8)}[kind]
        c=Char(loc,rz,'plain',mood,scale,suit=su); H=c.head; h=mat('phair',(.035,.014,.006),.45); hair(H,h); moustache(H,h)
        if kind=='per':
            cap((0,-.215,.84),(0,-.165,1.1),.062,white,c.body); tor((0,0,1.19),.115,.035,mat('scarf',(.55,.03,.02),.7),c.body)
            for d in(-1,1): cap((.075*d,-.215,.80),(.13*d,-.13,1.12),.03,mat('plap',(.13,.055,.02),.8),c.body)
        if kind=='smock':
            skirt(c,su,.35,.24)
            for z in(1.0,.85,.7,.55): sph((0,-.25 if z<.95 else -.215,z),.02,mat('btn',(.3,.3,.3),.4),c.body,seg=12)
            for d in(-1,1): box((.14*d,-.262,.62),(.13,.02,.12),su,c.body,bev=.008)
        if kind=='perjail': text('378',(0,-.262,.92),.12,mat('pup',(.004,)*3,.05),c.body,ext=.004)
        return c
    if kind=='staff':
        su=mat('smockm',(.80,.79,.74),.8);c=Char(loc,rz,'plain',mood,scale,suit=su);k=seed%2;h=mat('sth%d'%k,[(.45,.26,.08),(.28,.27,.26)][k],.5);hair(c.head,h);skirt(c,su,.35,.24)
        if k: hat(c.head,mat('ovr',(.03,.13,.42),.75),kind='cap')
        return c
    if kind=='plumber':
        b=mat('ovr',(.03,.13,.42),.75); c=Char(loc,rz,'plain',mood,scale,suit=b); H=c.head; h=mat('rhair',(.30,.09,.02),.5); hair(H,h); hat(H,b,kind='cap')
        for d in(-1,1): cap((.13*d,-.235,.84),(.12*d,-.13,1.14),.028,mat('strap',(.12,.06,.02),.6),c.body); sph((.13*d,-.25,.84),.026,mat('gold',(1,.6,.15),.2,1),c.body,seg=12)
        return c
    if kind=='painter':
        b=mat('artb',(.13,.22,.33),.8); c=Char(loc,rz,'plain',mood,scale,suit=b); H=c.head; g=mat('grey',(.42,.40,.37),.7); hair(H,g); hat(H,mat('beret',(.45,.03,.03),.8),kind='beret'); skirt(c,b,.34,.28); moustache(H,g)
        sph((0,-.20,.045),(.15,.12,.12),g,H); [sph((r.uniform(-.2,.2),-.265,r.uniform(.45,.95)),.022,mat('sp%d'%(i%3),[(.9,.6,.05),(.8,.05,.05),(.05,.5,.3)][i%3],.5),c.body,seg=10) for i in range(8)]
        return c
    if kind=='dealer':
        b=mat('dsuit',(.05,.13,.08),.7); c=Char(loc,rz,'plain',mood,scale,suit=b); H=c.head; g=mat('grey2',(.55,.53,.50),.7); cap((0,-.215,.84),(0,-.165,1.1),.062,white,c.body); cap((-.05,-.24,1.12),(.05,-.24,1.12),.03,mat('bow',(.5,.02,.05),.5),c.body)
        for d in(-1,1): sph((.30*d,.06,.38),(.10,.20,.19),g,H); tor((.125*d,-.345,.405),.105,.010,mat('gold',(1,.6,.15),.2,1),H,(pi/2,0,0))
        cap((-.03,-.36,.41),(.03,-.36,.41),.009,mat('gold'),H); moustache(H,g,1.15); return c
    if kind=='picasso':
        b=mat('pic',(.06,.065,.10),.8); c=Char(loc,rz,'plain',mood,scale,suit=b); H=c.head; h=mat('bhair',(.008,.007,.009),.35); hair(H,h,1); tube([(.18,-.18,.72),(.05,-.33,.66),(-.10,-.36,.60),(-.19,-.33,.53)],.05,h,H); cap((0,-.215,.84),(0,-.165,1.1),.062,white,c.body); tor((0,0,1.19),.115,.032,mat('pscf',(.75,.45,.05),.7),c.body); return c
    if kind=='guard':
        c=Char(loc,rz,'cop',mood,scale); moustache(c.head,mat('ghair',(.12,.05,.02),.5),1.1); return c
    if kind=='mona':
        b=mat('mdress',(.055,.06,.030),.75); c=Char(loc,rz,'plain',mood,scale,suit=b); H=c.head; h=mat('mhair',(.035,.014,.006),.42); sph((0,.10,.42),(.385,.33,.37),h,H,seg=40)
        for d in(-1,1):
            sph((.17*d,-.075,.59),(.22,.21,.135),h,H,rot=(0,.55*d,0))
            for j,(o,r_) in enumerate(((0,.085),(.05,.07),(-.045,.07))): tube([(.26*d,-.10+.03*j,.62),(.355*d+o*d,-.12+.05*j,.40),(.335*d+o*d,-.13+.05*j,.16),(.375*d+o*d,-.13+.05*j,-.04),(.32*d+o*d,-.17+.05*j,-.24),(.30*d+o*d,-.17+.05*j,-.40)],r_,h,H)
        tube([(-.33,-.13,.52),(-.18,-.265,.70),(0,-.27,.755),(.18,-.265,.70),(.33,-.13,.52)],.012,mat('veil',(.10,.07,.04),.6),H)
        for q in c.brow: q.scale=(.001,)*3
        sph((0,-.11,1.07),(.17,.10,.13),mat('skin'),c.body); tor((0,-.05,1.03),.20,.02,mat('mtrim',(.40,.25,.06),.5),c.body,(.35,0,0)); return c
    if kind=='con':      # Alcatraz inmates: 0 Morris, 1 John, 2 Clarence, 3 West, +10 = decades older
        k=seed%10; b=mat('denim',(.085,.16,.31),.8,noise=30); c=Char(loc,rz,'plain',mood,scale,suit=b); H=c.head
        hc=[(.012,.009,.010),(.12,.045,.015),(.42,.24,.07),(.36,.10,.025)][k] if seed<10 else (.50,.49,.47); h=mat('conh%d'%(k if seed<10 else 9),hc,.42)
        if seed==11: [sph((.30*d,.06,.38),(.10,.20,.19),h,H) for d in(-1,1)]
        else: hair(H,h,(1,-1,1,0)[k])
        if k==0 and seed<10: tube([(.20,-.17,.71),(.05,-.32,.67),(-.12,-.34,.62),(-.24,-.27,.56)],.05,h,H)
        if k==2: sph((.05,-.22,.72),(.20,.14,.09),h,H,rot=(.3,.2,0))
        if k==3: [sph((.315*d,-.09,.33),(.045,.07,.13),h,H,seg=16) for d in(-1,1)]
        if seed>=10: moustache(H,h,1.1)
        for q in c.brow:
            for o in q.children: o.data.materials.clear(); o.data.materials.append(h)
        tor((0,0,1.185),.115,.034,white,c.body)
        for d in(-1,1): cap((.05*d,-.225,1.02),(.15*d,-.115,1.15),.032,mat('denim2',(.12,.22,.40),.8),c.body)
        for z in(.95,.80,.66): sph((0,-.243 if z<.9 else -.23,z),.017,white,c.body,seg=12)
        text(['1441','1476','1485','1335'][k],(.125,-.232,.93),.075,mat('white'),c.body,ext=.003); tor((0,0,.58),.275,.026,mat('belt',(.15,.09,.04),.5),c.body).scale=(1,.84,1); return c
    # crowd
    f=kind=='lady' or(kind=='crowd' and r.random()<.42); cols=[(.18,.06,.05),(.06,.10,.20),(.20,.15,.09),(.07,.14,.10),(.22,.20,.19),(.15,.06,.16),(.03,.03,.04)]
    if f: cols=[(.45,.10,.13),(.10,.25,.38),(.50,.36,.14),(.14,.32,.22),(.42,.22,.36),(.55,.50,.42)]
    k=r.randrange(len(cols)); b=mat('cr%d%d'%(f,k),cols[k],.8); c=Char(loc,rz,'plain',mood,scale*r.uniform(.92,1.05),suit=b); H=c.head; hk=r.randrange(4); h=mat('crh%d'%hk,[(.03,.015,.008),(.25,.10,.03),(.45,.28,.09),(.3,.28,.27)][hk],.5); hair(H,h)
    if f: skirt(c,b,.44,.03); sph((0,.27,.34),(.2,.15,.2),h,H); hat(H,b,mat('fl%d'%(k%3),[(.9,.2,.25),(.95,.75,.3),(.9,.85,.8)][k%3],.6),'lady')
    else:
        q=r.randrange(3); hat(H,mat('straw',(.70,.52,.24),.8) if q==0 else mat('felt%d'%q,(.03,.028,.03) if q==1 else (.16,.11,.07),.8),mat('band%d'%(k%2),[(.5,.03,.03),(.03,.06,.2)][k%2],.6),('boater','bowler','cap')[q])
        cap((0,-.215,.84),(0,-.165,1.1),.055,white,c.body)
        if r.random()<.6: moustache(H,h)
    return c
