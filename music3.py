#!/usr/bin/env python3
"""Muse v3 music: bright pop groove 112 BPM, D major, marimba lead, message pops.
Deliberately different from Claude v2 / Muse v2 (120bpm pad+pluck)."""
import numpy as np, wave, os
SR, DUR, BPM = 44100, 37.5, 112
BEAT = 60 / BPM
N = int(SR * DUR); mix = np.zeros((N, 2)); rng = np.random.default_rng(21)

def add(sig, start, pan=0.0, gain=1.0):
    i = int(start * SR); j = min(N, i + len(sig))
    if j <= i: return
    s = sig[:j-i] * gain
    mix[i:j,0] += s * (1 - max(pan,0)*0.55); mix[i:j,1] += s * (1 + min(pan,0)*0.55)

def tone(f, dur, decay=8, harm=0.35):
    n = int(dur*SR); t = np.arange(n)/SR
    return (np.sin(2*np.pi*f*t) + harm*np.sin(2*np.pi*f*2*t) + 0.12*np.sin(2*np.pi*f*4*t)) * np.exp(-t*decay)

# D major chords: D  Bm  G  A  (roots + chord tones)
CH = [([73.42,110,146.83],[293.66,369.99,440.0]),
      ([61.74,92.5,123.47],[246.94,293.66,369.99]),
      ([49.0,98.0,146.83],[293.66,392.0,493.88]),
      ([55.0,110.0,164.81],[329.63,440.0,554.37])]
bars = int(DUR/(BEAT*4))+1
for bar in range(bars):
    roots, tones = CH[bar % 4]; t0 = bar*BEAT*4
    if t0 > DUR: break
    # soft chord stab on 1 and the "and of 3"
    for off in (0, BEAT*2.5):
        for f in tones: add(tone(f, .7, 5, .18), t0+off, pan=-.1, gain=.045)
    # bouncy bass 8ths root/fifth
    for s in range(8):
        f = roots[s % 3] * (2 if s in (3,6) else 1)
        add(tone(f, .3, 10, .1), t0+s*BEAT/2, gain=.14)
    # kick 1,3 + extra syncopation; shaker hats 16ths light
    for b in (0, 2, 3.5):
        n=int(.18*SR); t=np.arange(n)/SR
        fr = 120*np.exp(-t*16)+45
        add(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*13), t0+b*BEAT, gain=.20)
    for s in range(16):
        hn=int(.035*SR)
        hat=np.diff(rng.standard_normal(hn+1))*np.exp(-np.arange(hn)/SR*110)
        add(hat, t0+s*BEAT/4, pan=.25, gain=.028 if s%2 else .015)
    # clap-ish noise on 2,4 (later half only)
    if bar >= 4:
        for b in (1,3):
            n=int(.12*SR); nz=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*35)
            add(nz, t0+b*BEAT, pan=-.15, gain=.05)

# marimba lead melody (D major pentatonic), phrase per 2 bars, rests included
MEL = [587.33,None,739.99,880.0,None,739.99,659.25,None,
       587.33,None,493.88,587.33,739.99,None,659.25,None,
       880.0,None,739.99,587.33,None,659.25,739.99,None,
       987.77,880.0,None,739.99,659.25,None,587.33,None]
for rep in range(3):
    base = 1.07 + rep*BEAT*16
    for i,f in enumerate(MEL):
        if f is None: continue
        t = base + i*BEAT/2
        if t > DUR-1.2: break
        add(tone(f,.55,7,.4), t, pan=.18, gain=.085)
        add(tone(f/2,.4,8,.2), t, pan=-.18, gain=.03)

# message-send pops (two-tone blip) + UI pops + soft whooshes at scene changes
def blip(t, f1=880, f2=1320, g=.12):
    add(tone(f1,.16,16,.15), t, gain=g); add(tone(f2,.22,13,.15), t+.07, gain=g*.9)
for t in [1.2,5.0,10.3,15.6,20.9,26.2,31.6]: blip(t)                 # user sends
for t in [2.6,7.4,12.4,17.8,23.2,28.6,33.4]: blip(t,660,990,.09)    # Muse replies / settles
for t in [6.2,18.9,24.3,29.7]: add(tone(1560,.18,18,.1), t, gain=.07)  # taps/checks
for cut in [4.29,9.64,15.0,20.36,25.71,31.07]:
    n=int(.45*SR); nz=rng.standard_normal(n); out=np.zeros(n); st=0.0
    for i in range(n):
        a=.015+.45*(i/n)**2; st+=a*(nz[i]-st); out[i]=st*2.0
    out*=np.sin(np.linspace(0,np.pi,n))**2*.13
    add(out,cut-.22,pan=-.2); add(out*.85,cut-.18,pan=.2)
# finale: warm D major arp up + shimmer
for i,f in enumerate([293.66,369.99,440.0,587.33,739.99,880.0]):
    add(tone(f,1.6,2.2,.25), 35.2+i*.14, pan=(i%2)*.4-.2, gain=.07)

# fade + normalize
fade=int(.4*SR); mix[:fade]*=np.linspace(0,1,fade)[:,None]
fo=int(1.4*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]
mix *= .82/max(1e-9,np.abs(mix).max())
out=os.path.join(os.path.dirname(__file__),'app/assets/music.wav')
with wave.open(out,'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix*32767).astype(np.int16).tobytes())
print(out, DUR, 's', BPM, 'bpm')
