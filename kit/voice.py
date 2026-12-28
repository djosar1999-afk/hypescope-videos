import sherpa_onnx as s, numpy as np, soundfile as sf, json
import sys,os
V=sys.argv[1];K=os.path.dirname(os.path.abspath(__file__));D=K+'/dl/kokoro-en-v0_19/'
t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(kokoro=s.OfflineTtsKokoroModelConfig(model=D+'model.onnx',voices=D+'voices.bin',tokens=D+'tokens.txt',data_dir=D+'espeak-ng-data'),num_threads=2)))
# (scene, spoken, caption)
L=json.load(open(V+'.json'))['lines'];os.makedirs(V,exist_ok=True)
SR=24000;out=[np.zeros(int(.12*SR),'f4')];pos=.12;J=[];prev=None
for sc,sp,cap in L:
    a=np.array(t.generate(sp,sid=6,speed=1.12).samples,'f4')
    i=np.where(abs(a)>.012)[0];a=a[max(0,i[0]-400):i[-1]+1400]
    if prev and prev!=sc: g=.2;out.append(np.zeros(int(g*SR),'f4'));pos+=int(g*SR)/SR
    J.append(dict(scene=sc,cap=cap or sp,t0=pos,t1=pos+len(a)/SR))
    out.append(a);pos+=len(a)/SR
    out.append(np.zeros(int(.1*SR),'f4'));pos+=int(.1*SR)/SR
    prev=sc
sf.write(V+'/voice.wav',np.concatenate(out),SR);json.dump(J,open(V+'/t.json','w'),indent=0)
for j in J:print(j['scene'],round(j['t0'],2),round(j['t1'],2),j['cap'])
