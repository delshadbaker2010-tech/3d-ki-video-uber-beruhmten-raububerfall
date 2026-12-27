"""comedy sound toolbox, all synthesised here (no borrowed clips, so no copyright strikes)"""
from synth import *
def thump(): k=q(1.5);return np.tanh(2.2*np.sin(tau*(41*k+26*(1-np.exp(-k*14))))*np.exp(-k*3.2))+.5*fl(nz(1.5),260)*np.exp(-k*9)          # meme boom
def scratch():
    k=q(.55);f=900*np.abs(np.sin(tau*3.1*k))*np.exp(-k*1.6)+120;return (np.tanh(3*np.sin(tau*np.cumsum(f)/sr))*.5+noise(.55,700,6000)*np.abs(np.sin(tau*3.1*k)))*np.exp(-k*3)
def boing(): k=q(.7);return np.sin(tau*np.cumsum(190+150*np.exp(-k*5)+55*np.sin(tau*13*k)*np.exp(-k*3))/sr)*np.exp(-k*5)
def bonk(): k=q(.3);return (np.sin(tau*(420*k+30*(1-np.exp(-k*40))))+.6*np.sin(tau*1130*k))*np.exp(-k*22)
def pop(): k=q(.09);return np.sin(tau*np.cumsum(500+1500*k/.09)/sr)*np.sin(np.pi*k/.09)
def slide(d=1.6,a=1900,b=320): k=q(d);return env(np.sin(tau*np.cumsum(a*(b/a)**(k/d)*(1+.012*np.sin(tau*7*k)))/sr),.03,.08)
def kaching(): a=np.zeros(int(1.1*sr));x=metal(2.2,.12);a[:len(x)]+=x*.5;i=int(.11*sr);b=bell(1976,.95)+bell(2637,.95);a[i:i+len(b)]+=b*.6;return a
def crickets(d): k=q(d);return np.sin(tau*4300*k)*(np.sin(tau*17*k)>.1)*(np.sin(tau*1.15*k-.6)>.25)
def trombone():
    o=np.zeros(int(2.0*sr))
    for i,(n,L) in enumerate(((58,.32),(57,.32),(56,.32),(55,.95))):
        k=q(L);f=m(n)*(1+(.025*np.sin(tau*6*k) if i==3 else 0));x=env(fl(2*((np.cumsum(f*np.ones(len(k)))/sr)%1)-1,1500),.03,.08);j=int(.34*i*sr);o[j:j+len(x)]+=x
    return o
def levelup(): o=np.zeros(int(.9*sr));[o.__setitem__(slice(int(.07*i*sr),int(.07*i*sr)+int(.3*sr)),o[int(.07*i*sr):int(.07*i*sr)+int(.3*sr)]+(np.sign(np.sin(tau*m(n)*q(.3)))*.3+np.sin(tau*m(n)*q(.3)))*np.exp(-q(.3)*11)) for i,n in enumerate((72,76,79,84))];return o
def leveldown(): return sum(np.r_[np.zeros(int(.12*i*sr)),env(np.sign(np.sin(tau*m(n)*q(.16)))*.4,.005,.04),np.zeros(int(.12*(2-i)*sr))][:int(.38*sr)] for i,n in enumerate((60,55,49)))
def sparkle(): o=np.zeros(int(1.4*sr));[o.__setitem__(slice(int(.05*i*sr),int(.05*i*sr)+int(.7*sr)),o[int(.05*i*sr):int(.05*i*sr)+int(.7*sr)]+bell(m(n),.7)) for i,n in enumerate((84,88,91,96,100,103))];return o
def rewind(d=1.): k=q(d);return noise(d,900,5000)*(.5+.5*np.sin(tau*22*k))*.6+np.sin(tau*np.cumsum(700+1500*k/d+260*np.sin(tau*15*k))/sr)*.4
def pipe(): k=q(2.);return sum(a*np.sin(tau*f*k)*np.exp(-k*r) for f,a,r in((412,1,2.2),(1130,.8,2.8),(1784,.6,3.4),(2610,.5,4),(3990,.3,6)))+noise(2.,800,7000)*np.exp(-k*45)
def phonk(a,b,step,root,g=1.):
    """cheeky modern beat: long gliding 808, clap, busy hats, cowbell-like lead"""
    n=0;T=a
    while T<b-.03:
        s=n%16;r=root[(n//16)%len(root)]
        if s in(0,6,10): k=q(step*3.6);add(mus,env(np.tanh(2.*np.sin(tau*np.cumsum(m(r)*(1+.5*np.exp(-k*28)))/sr)),.004,.10),T,.34*g)
        if s in(0,6,10): add(mus,kick(),T,.55*g)
        if s in(4,12): add(mus,snap(),T,.40*g,.1);add(mus,snap(),T+.012,.2*g,-.2)
        add(mus,hat(),T,(.10 if s%2==0 else .05)*g,.3)
        if s in(7,15): add(mus,hat(),T+step*.5,.06*g,.3)
        c=(0,None,0,3,None,0,None,7,None,5,None,3,0,None,-2,None)[s]
        if c is not None: k=q(.22);f=m(r+24+c);add(mus,(np.sign(np.sin(tau*f*k))*.35+np.sign(np.sin(tau*f*1.48*k))*.2)*np.exp(-k*15),T,.13*g,-.35)
        n+=1;T+=step
def bass_walk(a,b,step,notes,g=.3):
    """sneaky plucked bass + finger snaps"""
    T=a;i=0
    while T<b-.05: k=q(.4);f=m(notes[i%len(notes)]);add(mus,(np.sin(tau*f*k)+.5*np.sin(2*tau*f*k)+.2*np.sin(3*tau*f*k))*np.exp(-k*7)*np.minimum(1,k*300),T,g);(add(mus,snap(),T,.16,.3) if i%2 else 0);T+=step;i+=1
