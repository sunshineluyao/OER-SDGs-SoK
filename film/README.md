# Render the 30-second OER Atlas film

The film follows one translated lesson through the same three questions as the report’s graphical abstract. Historical records explain how code and data joined course materials. Production records reveal where permissions change. The last research question asks what learners can do unaided. The opening and closing scenes connect those questions to a teacher’s next decision.

From this directory, run the following commands with Node.js 22 or 24, Python 3, FFmpeg and Chromium installed. Install Liberation Sans for the published typography.

```sh
npm ci
npm run render
cd ..
python scripts/film_previews.py
```

Wanim constructs the three-dimensional globe curves. Remotion composes the five scenes at 24 frames per second using spring motion, depth-sorted geometry, separate foreground and background layers, animated paths and transitions. FFmpeg combines the 720 frames, original score and versioned narration into the 1280 × 720 H.264 film at `space/media/oer-film.mp4`. The default render reads the supplied narration. Set `OER_CHROMIUM` to a local Chromium executable or `OER_RENDER_WORKERS` to change the default of three render workers.

`storyboard.json` contains the script and chapter times used by both the animation and the Space. `score.py` generates the instrumental track from code. The original stock-voice narration is preserved as `narration.wav`; the English WebVTT captions carry the timing of each spoken sentence.

## Regenerate the narration

Use Python 3.12 and FFmpeg. Download the ONNX voice and its matching JSON configuration from the linked model revision into the same directory. The regeneration script verifies both source hashes, reads the storyboard, synthesizes the five passages and fits them to the published chapter timings. Different inference runtimes may produce small waveform differences. The supplied WAV is the input used for the released mix.

```sh
python -m venv .voice-env
. .voice-env/bin/activate
python -m pip install piper-tts==1.4.2
python voice.py /path/to/en_US-ljspeech-medium.onnx
```

[Voice model and configuration at the source revision](https://huggingface.co/rhasspy/piper-voices/tree/a6a610ca99eea18a5730d7db5b46ad129b80d5ac/en/en_US/ljspeech/medium) · [Voice creator and public-domain terms](https://brycebeattie.com/files/tts/) · [LJ Speech recordings](https://keithito.com/LJ-Speech-Dataset/)

The original reproduction scripts use the MIT License. Wanim and React publish MIT terms. Remotion uses its own license with eligibility conditions. Piper is an optional synthesis tool installed separately. The downloadable Space contains the finished film and captions. [Remotion terms](https://www.remotion.dev/license) · [Piper](https://github.com/OHF-Voice/piper1-gpl) · [Component credits](../space/CREDITS.md)
