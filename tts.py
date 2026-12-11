import argparse
import numpy as np
import soundfile as sf
from kokoro import KPipeline

SR = 24000

def main():
    p = argparse.ArgumentParser(description="Kokoro-82M text-to-speech")
    p.add_argument("text", help="text to speak, or @file.txt to read it from a file")
    p.add_argument("-o", "--out", default="out.wav")
    p.add_argument("-v", "--voice", default="af_heart", help="e.g. af_heart, af_bella, am_michael, bf_emma, bm_george")
    p.add_argument("-s", "--speed", type=float, default=1.0)
    p.add_argument("-l", "--lang", default="a", help="a=US English, b=UK English, e/f/h/i/j/p/z: see Kokoro docs")
    p.add_argument("--gap", type=float, default=0.25, help="seconds of silence between paragraphs")
    p.add_argument("--timings", action="store_true", help="print start/end seconds of each paragraph")
    a = p.parse_args()

    text = open(a.text[1:], encoding="utf-8").read() if a.text.startswith("@") else a.text
    pipe = KPipeline(lang_code=a.lang, repo_id="hexgrad/Kokoro-82M")
    gap = np.zeros(int(a.gap * SR), np.float32)
    chunks, t = [], 0.0
    for para in [x.strip() for x in text.split("\n") if x.strip()]:
        audio = np.concatenate([r.audio.numpy() for r in pipe(para, voice=a.voice, speed=a.speed)])
        if a.timings:
            print(f"{t:6.2f} {t + len(audio) / SR:6.2f}  {para}")
        chunks += [audio, gap]
        t += (len(audio) + len(gap)) / SR
    sf.write(a.out, np.concatenate(chunks[:-1]), SR)
    print(f"wrote {a.out} ({t - a.gap:.2f}s)")

if __name__ == "__main__":
    main()
