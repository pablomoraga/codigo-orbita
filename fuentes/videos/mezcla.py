import numpy as np, json, sys
from scipy.io import wavfile
from scipy.signal import butter,lfilter
key=sys.argv[1];P=json.load(open('plan.json'))[key];kn=P['kn']
def f(o):
    for (n0,o0),(n1,o1) in zip(kn,kn[1:]):
        if o0<=o<=o1: return n0+(o-o0)*(n1-n0)/(o1-o0)
    return o
SR=44100;D=kn[-1][0];n=int(SR*D);t=np.arange(n)/SR;rng=np.random.default_rng(5);out=np.zeros(n)
def env(a,b,fi=.05,fo=.05):
    e=np.zeros(n);m=(t>=a)&(t<b);x=t[m];e[m]=np.minimum(np.clip((x-a)/fi,0,1),np.clip((b-x)/fo,0,1));return e
def tone(fr,a,b,amp,fi=.005,fo=.02): return np.sin(2*np.pi*fr*t)*amp*env(a,b,fi,fo)
bb,aa=butter(2,[600/(SR/2),6000/(SR/2)],'band');st=lfilter(bb,aa,rng.standard_normal(n));st/=np.abs(st).max()
drone=np.sin(2*np.pi*55*t)*.5+np.sin(2*np.pi*82.4*t)*.3+np.sin(2*np.pi*110*t+np.sin(2*np.pi*.2*t))*.2
out+=drone*.06*env(.3,D-.4,2,1.5)
if key=='inicio':
    cuts=[11,19,27.5,36,45]
    stat=np.clip(env(0,f(4.3),.05,1.2)*.9+env(f(51.6),f(53.4),.6,.3)*.8+env(f(57.2),f(59),.6,.2)*.9,0,1)
    al=np.where((t*2.5)%1<.5,880,660);ph=2*np.pi*np.cumsum(al)/SR
    out+=(np.sign(np.sin(ph))*.5+np.sin(ph)*.5)*.06*env(f(4.2),f(10.8),.1,.6)
    for k,fr in enumerate([1650,1250,900]): out+=tone(fr,f(51.1)+k*.14,f(51.1)+k*.14+.1,.16)
    for fr in [261.6,329.6,392,523.3]: out+=np.sin(2*np.pi*fr*t)*.07*env(f(53.3),f(58.6),.8,1.6)
else:
    cuts=[10,18,26,34]
    stat=np.clip(env(0,3.2,.05,1.0)*.9+env(f(45.2),f(46),.4,.1)*.9,0,1)
    for i in range(7): a=3.6+i*.75+.4;out+=tone(1500,a,a+.07,.12)
    out+=np.sin(2*np.pi*np.cumsum(300+500*np.clip((t-10)/7.5,0,1))/SR)*.08*env(10,17.6,.3,.6)
    for j,fr in enumerate([523.3,659.3,784]): out+=np.sin(2*np.pi*fr*t)*.08*env(17.5+j*.15,19.5,.02,1.2)
    for k,fr in enumerate([1650,1250,900]): out+=tone(fr,f(39.8)+k*.14,f(39.8)+k*.14+.1,.16)
    for fr in [261.6,329.6,392,523.3,659.3]: out+=np.sin(2*np.pi*fr*t)*.07*env(f(40.3),f(45.6),.6,1.4)
for c in cuts: stat=np.maximum(stat,.35*env(f(c)-.15,f(c)+.15,.05,.1))
out+=st*stat*.35
vstarts=P['voz'];names=['voz-%s%d'%(key,i+1) for i in range(len(vstarts))]
for s,(nm) in zip(vstarts,names):
    for k,fr in enumerate([1250,1650]): out+=tone(fr,s-.4+k*.12,s-.4+k*.12+.09,.16)
voice=np.zeros(n)
for s,nm in zip(vstarts,names):
    sr,v=wavfile.read('voz/%s.wav'%nm);v=v.astype(float)/32768;i=int(s*SR);voice[i:i+len(v)]+=v[:n-i]
vm=np.convolve(np.abs(voice),np.ones(2205)/2205,'same');duck=1-0.45*np.clip(vm*12,0,1)
out=out/np.abs(out).max()*.55*duck+voice/np.abs(voice).max()*.85
out=np.clip(out/max(1,np.abs(out).max())*.95,-1,1)
wavfile.write('mezcla_%s.wav'%key,SR,(out*32767).astype(np.int16));print(key,D)
