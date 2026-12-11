# kokoro-tts

Local text-to-speech with [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M). Runs on CPU; the model downloads from Hugging Face on first use.

```
uv sync
uv run tts.py "Hello there." -o hello.wav
uv run tts.py @script.txt -o narration.wav -v af_heart --timings
```

Each non-empty line of the input is one paragraph; `--timings` prints where each one starts and ends, which is handy for syncing captions.
