# Pad ambiental sintetizado (libre de derechos), 60 s. Uso: python3 musica.py [v2]
import numpy as np, wave, sys
V2=len(sys.argv)>1
SR,D=48000,60.0; t=np.arange(int(SR*D))/SR
n=lambda m:440*2**((m-69)/12)
# Fmaj9 - Am7 - Dm9 - Cmaj7 (15 s c/u)
CH=[[41,53,57,60,64,67],[45,52,57,60,64,67],[38,50,53,57,60,64],[36,48,52,55,59,64]]
out=np.zeros((len(t),2))
for k,ch in enumerate(CH):
    a,b=k*15-1.5,(k+1)*15+1.5
    env=np.clip((t-a)/3,0,1)*np.clip((b-t)/3,0,1); env=env**1.5
    for i,m in enumerate(ch):
        for det,pan in [(-0.12,0.3),(0.12,0.7)]:
            f=n(m)*2**(det/12)
            w=np.sin(2*np.pi*f*t+np.sin(2*np.pi*0.1*t+i))*(0.6 if m<50 else 0.25)
            w+=0.08*np.sin(2*np.pi*2*f*t)
            out[:,0]+=w*env*(1-pan); out[:,1]+=w*env*pan
# campanitas suaves al cambio de escena
BELLS=[(6,76),(14,79),(23,76),(32,81),(40,79),(48,76),(55,72),(55.02,79)] if V2 else [(6,76),(12.5,79),(19.5,76),(27.5,81),(36.5,79),(43.5,76),(50,74),(55,72),(55.02,79)]
for s0,m in BELLS:
    idx=t>=s0; tt=t[idx]-s0; b=np.sin(2*np.pi*n(m)*tt)*np.exp(-tt*1.6)*0.5
    out[idx,0]+=b*0.9; out[idx,1]+=b
# reverb simple
ir=np.random.default_rng(1).standard_normal(int(SR*2.5))*np.exp(-np.arange(int(SR*2.5))/SR*2.2)*0.02
for c in range(2): out[:,c]=out[:,c]+np.convolve(out[:,c],ir)[:len(t)]
out*=np.clip(t/2,0,1)[:,None]*np.clip((D-t)/2.5,0,1)[:,None]
out=out/np.abs(out).max()*0.5
with wave.open('musica_modo_accion.wav' if V2 else 'musica.wav','wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes())
