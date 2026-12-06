"""Synthesize a 30-second original ambient score. No samples or recordings are used."""
import math,struct,sys,wave
rate=44100
chords=[(130.81,196,261.63,329.63),(110,164.81,220,293.66),(146.83,220,293.66,369.99),(98,146.83,196,293.66),(130.81,196,261.63,392)]
with wave.open(sys.argv[1],'wb') as out:
 out.setparams((1,2,rate,0,'NONE','not compressed'))
 for second in range(30):
  samples=bytearray()
  for j in range(rate):
   t=second+j/rate;i=int(t/6);lt=t%6;beat=t%0.75;freq=chords[i];fade=min(1,t/.8,(30-t)/1.25)
   env=min(1,lt/.9,(6-lt)/.6);pad=sum(math.sin(2*math.pi*k*t+.12*math.sin(.5*t)) for k in freq)/4
   pluck=math.sin(2*math.pi*(freq[int(t/.75)%4]*2)*beat)*math.exp(-beat*6)*min(1,beat*60)
   pulse=math.sin(2*math.pi*59*beat)*math.exp(-beat*11)*min(1,beat*48)
   samples.extend(struct.pack('<h',round(12500*fade*(.48*env*pad+.20*pluck+.12*pulse))))
  out.writeframes(samples)
