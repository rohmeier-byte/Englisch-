# Synthetisiert den Soundtrack komplett selbst (keine Fremdquellen, keine Lizenzfragen).
import numpy as np, wave, sys
sr=44100; DUR=48.5; N=int(sr*DUR); rng=np.random.default_rng(7)
def buf(): return np.zeros(N)
def add(b,start,sig,g=1.0):
    i=int(start*sr)
    if i>=N or i<0: return
    j=min(N,i+len(sig)); b[i:j]+=sig[:j-i]*g
def tt(n): return np.arange(n)/sr
def kick():
    t=tt(int(.5*sr)); f=42+130*np.exp(-t*30); ph=2*np.pi*np.cumsum(f)/sr
    return np.sin(ph)*np.exp(-t*7)+0.25*np.exp(-t*400)*rng.standard_normal(len(t))
def clap():
    n=int(.3*sr); t=tt(n); nz=np.diff(rng.standard_normal(n),prepend=0)
    e=np.exp(-t*22)+0.8*np.exp(-np.abs(t-.012)*300)+0.6*np.exp(-np.abs(t-.024)*300)
    return nz*e*.5
def hat(d=60):
    n=int(.12*sr); t=tt(n); return np.diff(rng.standard_normal(n),n=2,prepend=[0,0])*np.exp(-t*d)*.35
def saw(f,n,h=10):
    t=tt(n); s=np.zeros(n)
    for k in range(1,h+1):
        if f*k<sr/2-1000: s+=np.sin(2*np.pi*f*k*t)/k
    return s*.55
def bass(f,dur):
    n=int(dur*sr); t=tt(n); return (saw(f,n,7)*.6+np.sin(2*np.pi*f*t)*.7)*np.exp(-t*5)*(1-np.exp(-t*200))
def padn(freqs,dur):
    n=int((dur+.6)*sr); t=tt(n); s=np.zeros(n)
    for f in freqs:
        for d in (0.997,1.003): s+=saw(f*d,n,5)
    env=np.minimum(1,t/.5)*np.minimum(1,np.maximum(0,(dur+.6-t)/.6))
    return s*env*.12
def pluck(f,dur=.5):
    n=int(dur*sr); t=tt(n); return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.2*np.sin(6*np.pi*f*t))*np.exp(-t*15)*(1-np.exp(-t*600))
def bell(f,dur=2.5,g=1):
    n=int(dur*sr); t=tt(n)
    s=np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*3)+.3*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*6)
    return s*np.exp(-t*2.2)*(1-np.exp(-t*800))*g
def riser(a,b,top=1.0):
    n=int((b-a)*sr); t=tt(n); x=t/(b-a)
    nz=np.diff(rng.standard_normal(n),prepend=0)*(x**2)*.5
    f=200*(10**(x*1.2)); sw=np.sin(2*np.pi*np.cumsum(f)/sr)*(x**2)*.25
    return (nz+sw)*top
def impact(g=1):
    n=int(2.2*sr); t=tt(n); sub=np.sin(2*np.pi*38*t)*np.exp(-t*2.2)
    crash=np.diff(rng.standard_normal(n),prepend=0)*np.exp(-t*2.5)*.5
    return (sub*1.1+crash)*g
def snare():
    n=int(.25*sr); t=tt(n); return (np.diff(rng.standard_normal(n),prepend=0)*.6+np.sin(2*np.pi*190*t)*.5)*np.exp(-t*20)*.6
def shift(x,s): 
    y=np.zeros_like(x); y[s:]=x[:len(x)-s]; return y

BEAT=.5
K=buf();C=buf();H=buf();B=buf();P=buf();A=buf();FX=buf();CH=buf()
kicks=[]
chords=[[220,261.63,329.63],[174.61,220,261.63],[261.63,329.63,392],[196,246.94,293.66]]
roots=[55,43.65,65.41,49.0]
# Pad die ganze Zeit, Takte à 2 s
for bar in range(25):
    t0=bar*2.0; ch=chords[bar%4]
    g=.5 if t0<3 else 1.0
    if 38.5<=t0<43.5 or 31.5<=t0<38.5: g=1.1
    add(P,t0,padn(ch,2.0),g)
# Intro: Uhrticken, Riser
for k in range(6): add(H,k*BEAT,hat(90)*1.8*(0.6+0.4*(k%2)))
add(FX,2.0,riser(2.0,3.0),1.0)
add(K,1.55,kick(),.9); add(H,1.55,hat(40)*2.5)
# Groove 3.0 bis 16.0 und 21.0 bis 25.0
def groove(a,b,claps=True):
    t=a
    while t<b-1e-6:
        beat=int(round((t-a)/BEAT))
        add(K,t,kick(),1.0); kicks.append(t)
        add(H,t+BEAT/2,hat(),1.0)
        if claps and beat%2==1: add(C,t,clap(),1.0)
        t+=BEAT
    # Bass in Achteln
    t=a
    while t<b-1e-6:
        bar=int(t//2); r=roots[bar%4]
        for h in range(4):
            tt0=t+h*.25
            if tt0<b: add(B,tt0,bass(r*(2 if h%2==1 and (int(tt0*4)%8==3) else 1),.24),.9)
        t+=1.0
groove(3.0,8.5,claps=False); groove(8.5,31.5); groove(43.5,47.5)
# Arp 6.0–16.0 und 21.0–25.0
def arp(a,b):
    t=a; i=0
    while t<b-1e-6:
        bar=int(t//2); ch=chords[bar%4]; pat=[0,1,2,1,0,1,2,1]
        f=ch[pat[i%8]]*2 if (i//8)%2==0 else ch[pat[i%8]]*4
        add(A,t,pluck(f),.55); t+=.125; i+=1
arp(8.5,31.5); arp(43.5,47.5)
# Breakdown 16–21: sanfter Herzschlag und Sternenglöckchen
for bar in range(8,10):
    pass
for k in range(0,10): add(K,38.5+k*1.0,kick(),.35)
bells=[880,1046.5,1174.7,1318.5,1568,1760,2093,2349,2637,3136]
for i,f in enumerate(bells): add(CH,39.0+i*.33,bell(f,2.2,.45))
for f in (880,1318.5,1760,2093): add(CH,42.0,bell(f,3.2,.5))
for k in range(0,7): add(K,31.5+k*2.0,kick(),.3)
for f in (880,1318.5,1760,2093): add(CH,36.4,bell(f,3.0,.45))
# Aufbau 19–21
add(FX,41.5,riser(41.5,43.5),1.1)
t=42.0; d=.25
while t<43.5:
    add(C,t,snare(),.9); t+=d; d=max(.0625,d*.82)
# Einschläge
add(FX,3.0,impact(.8)); add(FX,5.0,impact(.7)); add(FX,5.5,impact(.7)); add(FX,8.5,impact(1.1)); add(FX,43.5,impact(1.2))
add(K,8.5,kick(),1.4); add(K,43.5,kick(),1.4)
add(FX,7.5,riser(7.5,8.5),.8)
# Schluss-Akkord
for f in (220,329.63,440,659.26): add(CH,47.5,bell(f,1.2,.4))
# Sidechain
sc=np.ones(N)
for k in kicks+[8.5,43.5]:
    i=int(k*sr); n=int(.28*sr)
    if i+n<N: sc[i:i+n]=np.minimum(sc[i:i+n],1-.7*np.exp(-tt(n)*14))
# Echo für Arp
A=A+.4*shift(A,int(.375*sr))+.16*shift(A,int(.75*sr))
import json,os,subprocess
VO=[('vo1',3.2,1.1),('vo2',6.6,1.1),('vo3',8.5,1.1),('mo',11.65,1.1),('di',15.65,1.15),('mi',19.65,1.1),('do',23.65,1.1),('fr',27.65,1.1),('mind',31.7,1.06),('stars',38.7,1.1),('endl',43.8,1.1)]
vodir=os.environ.get('VODIR','')
VOBUS=buf(); vomask=np.zeros(N)
for name,st,tempo in VO:
    f=os.path.join(vodir,name+'.mp3') if vodir else ''
    if not f or not os.path.exists(f): continue
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-af','atempo=%s,aresample=%d'%(tempo,sr),'-ac','1','-f','s16le','-'],capture_output=True).stdout
    sig=np.frombuffer(raw,dtype=np.int16).astype(np.float64)/32768
    add(VOBUS,st,sig,1.0); i0=int(st*sr); vomask[i0:i0+len(sig)]=1
cs=np.cumsum(np.concatenate([[0],vomask])); k=int(.25*sr)
smooth=(cs[k:]-cs[:-k])/k; smooth=np.concatenate([smooth,np.zeros(N-len(smooth))])[:N]
duck=1-.5*np.clip(smooth*1.3,0,1)
dry=(K*1.0+C*.9+H*.8+(B*.9+P*.9+A*.8)*sc+FX*.55+CH*.9)*duck+VOBUS*1.6
wetsrc=P*.6+A*.6+C*.5+CH*1.0+FX*.2
# Hall
ir=np.exp(-tt(int(1.8*sr))*3.2)
irL=rng.standard_normal(len(ir))*ir; irR=rng.standard_normal(len(ir))*ir
M=1<<23; F=np.fft.rfft(wetsrc,M)
wl=np.fft.irfft(F*np.fft.rfft(irL,M),M)[:N]*.05; wr=np.fft.irfft(F*np.fft.rfft(irR,M),M)[:N]*.05
t=tt(N); pan=.5+.15*np.sin(2*np.pi*.1*t)
Lc=dry*(1-pan*.4)+wl; Rc=dry*(1-(1-pan)*.4)+wr
m=np.tanh(np.stack([Lc,Rc])*.9)
fade=np.minimum(1,t/.15)*np.minimum(1,np.maximum(0,(DUR-t)/1.2))
m=m*fade; m=m/np.abs(m).max()*.80
pcm=(m.T*32767).astype(np.int16)
with wave.open(sys.argv[1],'wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes(pcm.tobytes())
print('ok',pcm.shape)
