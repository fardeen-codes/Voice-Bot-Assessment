# 🗣️ Hindi Voice Bot (Short README)

## What it does

Real-time Hindi voice bot for Ola driver support.

Flow: Mic → STT (Gemini) → LLM (Gemini) → TTS (gTTS) → Speaker

## Quick start

1) Install deps
```bash
pip install -r requirements.txt
```

2) Set API key (choose one)
- .env (recommended): create `.env`
```env
GEMINI_API_KEY=your-gemini-key
```
- or environment
```bash
export GEMINI_API_KEY=your-gemini-key
```

3) Run
```bash
python app.py
```

## Notes

- Requires microphone and speakers.
- Internet needed for Gemini and gTTS.
- To enforce a fixed support flow, add validation between STT and LLM.
