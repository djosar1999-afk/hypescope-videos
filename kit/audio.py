import sys
V=sys.argv[1]
import json as _j;_c=_j.load(open(V+'.json'));BP,RT=_c['bpm'],_c['roots']
import numpy as np, soundfile as sf, json
SR=48000;T=json.load(open(V+'/t.json'));END=T[-1]['t1']+1.0;N=int(END*SR)
v,_=sf.read(V+'/voice.wav');v=np.interp(np.arange(N)/SR,np.arange(len(v))/24000,v,right=0)
m=np.zeros(N+SR*2);rng=np.random.default_rng(1);bpm=BP;b=60/bpm
def add(x,t,g):
    i=int(t*SR);e=min(len(m),i+len(x));
    if i>=0:m[i:e]+=g*x[:e-i]
tt=lambda d:np.arange(int(d*SR))/SR
k=tt(.28);kick=np.sin(2*np.pi*(48*k+ 9*(1-np.exp(-k*28))/1.0))*np.exp(-k*13)
h=tt(.05);hat=np.diff(rng.normal(size=len(h)+1))*np.exp(-h*90)*.5
c=tt(.16);clap=np.diff(rng.normal(size=len(c)+1))*np.exp(-c*28)*.5
roots=RT
f=lambda n:440*2**((n-69)/12)
for q in range(int(END/b)):
    t=q*b;r=roots[(q//8)%4]
    add(kick,t,.55); add(hat,t+b/2,.10)
    if q%2:add(clap,t,.16)
    for o,n in((0,0),(.5,0),(.75,12)):
        x=tt(b*.4);w=sum(np.sin(2*np.pi*f(r+n)*j*x)/j for j in(1,2,3))*np.exp(-x*7);add(w,t+o*b,.20)
    x=tt(b*.35);n=r+24+[0,3 if r==RT[0] else 4,7,12][q%4];add(np.sin(2*np.pi*f(n)*x)*np.exp(-x*12),t+b/2,.10)
m=m[:N]
env=np.convolve(abs(v[::480]),np.ones(14)/14,'same');env=np.interp(np.arange(N),np.arange(len(env))*480,env)
m*=1-.55*np.clip(env/.05,0,1)
fx=np.zeros(N+SR)
prev=None
for j in T:
    if j['scene']!=prev and prev:
        x=tt(.3);w=np.convolve(rng.normal(size=len(x)),np.ones(12)/12,'same')*np.sin(np.pi*x/.3)**2
        i=int((j['t0']-.25)*SR);fx[i:i+len(x)]+=w*.35
    prev=j['scene']
g=([j for j in T if j['scene']=='gauge'] or [T[-1]])[0];x=tt(1.2)
i=int((g['t0']+1.15)*SR);fx[i:i+len(x)]+=.16*sum(np.sin(2*np.pi*f(n)*x) for n in(69,73,76,81))*np.exp(-x*4)
fade=np.clip((END-np.arange(N)/SR)/.8,0,1)
o=v*1.0+(m*.42+fx[:N])*fade
sf.write(V+'/mix.wav',np.repeat((o/abs(o).max()*.9)[:,None],2,1),SR)
