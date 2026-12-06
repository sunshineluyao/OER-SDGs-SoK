"""Optionally regenerate the stock synthetic narration and its timed English captions."""
import argparse
import hashlib
import json
import math
import re
import subprocess
import tempfile
import textwrap
import wave
from array import array
from pathlib import Path

from piper import PiperVoice, SynthesisConfig

ROOT = Path(__file__).resolve().parent
MODEL_HASH = "6f52a751e2349abe7a76735eb09dc1875298c77ea2342ffd2fef79ff81b87f22"
CONFIG_HASH = "141d612cc0a95ed7efc1ca936b845c2364967f2e9217c5dbfcf69fc4d6c65860"
RATE = 22050

def stamp(second):
    ms=round(second*1000)
    return f"00:{ms//60000:02d}:{(ms//1000)%60:02d}.{ms%1000:03d}"

def make(model):
    for path,expected in [(model, MODEL_HASH),(Path(str(model)+'.json'), CONFIG_HASH)]:
        if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
            raise ValueError(f"Unexpected voice source: {path.name}")
    voice=PiperVoice.load(model)
    track=array('h',[0])*(30*RATE)
    captions=['WEBVTT','']
    with tempfile.TemporaryDirectory() as tmp:
        for scene in json.loads((ROOT/'storyboard.json').read_text()):
            sentences=re.findall(r'[^.!?]+[.!?]?',scene['voice'])
            chunks=[]
            for i,sentence in enumerate(sentences):
                raw=Path(tmp)/f'{i}.wav'
                with wave.open(str(raw),'wb') as out:
                    voice.synthesize_wav(sentence.strip().replace('OER','O E R'),out,syn_config=SynthesisConfig(length_scale=.94,noise_scale=.54,noise_w_scale=.63))
                with wave.open(str(raw),'rb') as inp:
                    samples=array('h');samples.frombytes(inp.readframes(inp.getnframes()))
                audible=[i for i,amp in enumerate(samples) if abs(amp)>160]
                if audible:samples=samples[max(0,audible[0]-750):min(len(samples),audible[-1]+1300)]
                chunks.append(samples)
            limit=scene['end']-scene['start']-.33
            duration=sum(map(len,chunks))/RATE+.12*(len(chunks)-1)
            speed=max(1,duration/limit)
            cursor=round((scene['start']+.13)*RATE)
            for sentence,chunk in zip(sentences,chunks):
                pcm=subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar',str(RATE),'-ac','1','-i','pipe:0','-af',f'atempo={speed:.4f}','-f','s16le','pipe:1'],input=chunk.tobytes(),stdout=subprocess.PIPE,check=True).stdout
                seg=array('h');seg.frombytes(pcm)
                stop=min(cursor+len(seg),round((scene['end']-.04)*RATE));track[cursor:stop]=seg[:stop-cursor]
                captions.extend([f'{stamp(cursor/RATE)} --> {stamp(stop/RATE)}',*textwrap.wrap(sentence.strip(),43),''])
                cursor=stop+round(.12*RATE/speed)
            print(scene['chapter'],f'{speed:.2f}x',flush=True)
    with wave.open(str(ROOT/'narration.wav'),'wb') as out:
        out.setparams((1,2,RATE,0,'NONE','not compressed'));out.writeframes(track.tobytes())
    (ROOT.parent/'space/media/oer-film.vtt').write_text('\n'.join(captions)+'\n')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('model',type=Path);make(ap.parse_args().model)
