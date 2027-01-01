import numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt,resample_poly
from render import V,plan
SR=48000;rng=np.random.default_rng(3)
def env(n,a,d):
    t=np.arange(n)/SR;return np.minimum(t/a,1)*np.exp(-t/d)
f=lambda m:440*2**((m-69)/12)
def pluck(m,d=.5):
    n=int(d*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*f(m)*t)+.35*np.sin(4*np.pi*f(m)*t)*np.exp(-t*9))*env(n,.004,d/3.2)
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
kick=(lambda t:np.sin(2*np.pi*(48*t+3.2*(1-np.exp(-t*30))))*np.exp(-t*11))(np.arange(int(.3*SR))/SR)
hat=bp(rng.standard_normal(int(.05*SR)),6000,14000)*env(int(.05*SR),.001,.012)
n=int(.4*SR);wh=bp(rng.standard_normal(n),500,5000)*np.sin(np.pi*np.arange(n)/n)**2
popn=(lambda t:np.sin(2*np.pi*(420*t+900*t*t))*np.exp(-t*28))(np.arange(int(.15*SR))/SR)
PR={0:[(57,60,64),(53,57,60),(48,52,55),(55,59,62)],1:[(50,53,57),(46,50,53),(53,57,60),(48,52,55)],2:[(52,55,59),(48,52,55),(50,54,57),(47,50,54)]}
import os
os.makedirs('o',exist_ok=True)
for j,v in enumerate(V):
    if os.environ.get('ONLY') and v['id'][0] not in os.environ['ONLY'].split(): continue
    pl,T=plan(v);N=int(T*SR);vo=np.zeros(N+SR);mu=np.zeros(N+SR*3);fx=np.zeros(N+SR)
    add=lambda b,x,t,g:b.__setitem__(slice(int(t*SR),int(t*SR)+len(x)),b[int(t*SR):int(t*SR)+len(x)]+x*g)
    for s in pl:
        x=resample_poly(s['x'],2,1);r=np.sqrt((x[np.abs(x)>.02]**2).mean());x=x*(.13/r);k=240;x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k)
        add(vo,x,s['start']+.12,1);add(fx,popn,s['start']+.1,.16)
        if s['i']:add(fx,wh,s['start']-.12,.22)
    if v.get('look')=='dev':                      # devotional bed: tanpura-like drone, soft bells, Bhupali plucks, no drums
        tt=np.arange(len(mu))/SR;sa=130.81
        for fr,g in [(sa,1),(sa*1.5,.7),(sa*2,.8),(sa/2,.9)]:
            mu+=g*.05*sum(np.sin(2*np.pi*fr*h*tt+h)*(1/h)*(1+.3*np.sin(2*np.pi*(.11+h*.013)*tt)) for h in range(1,7))
        sc=[0,2,4,7,9,12,14,16];b=60/72;t=0;i=0
        while t<T:
            if i%16==0:
                n=int(3.5*SR);x=np.arange(n)/SR;bl=sum(np.sin(2*np.pi*sa*4*r*x)*np.exp(-x*(1.2+r)) for r in (1,2.76,5.4))*.5;add(mu,bl,t,.22)
            if i%2==0 and rng.random()<.8:add(mu,pluck(48+sc[int(rng.integers(0,8))]+12,1.2),t,.12)
            t+=b/2;i+=1
        t=T
    bpm=[100,104,92,98,96][j%5];b=60/bpm;pr=PR[j%3];t=0 if v.get('look')!='dev' else T;i=0
    while t<T:
        c=pr[(i//8)%4]
        if i%2==0:add(mu,kick,t,.5 if i%4==0 else .28)
        add(mu,hat,t,.12 if i%2 else .06);add(mu,pluck([c[0],c[1],c[2],c[1]+12][i%4]+12),t,.16)
        if i%8==0:
            m=int(4*b*SR)
            for q in c:add(mu,np.sin(2*np.pi*f(q)*np.arange(m)/SR)*np.sin(np.pi*np.arange(m)/m)**.5,t,.05)
            add(mu,pluck(c[0]-12,1.4),t,.35)
        t+=b/2;i+=1
    e=np.sqrt(np.convolve(vo**2,np.ones(4800)/4800,'same'))[:N];duck=1-.62*np.clip(e/.05,0,1)
    m=vo[:N]+mu[:N]*.2*duck+fx[:N]*.55;m[-SR//2:]*=np.linspace(1,0,SR//2)
    sf.write(f"o/{v['id']}.wav",np.clip(m,-.99,.99),SR)
