# 🏗️ Voice Bot Architecture (Short)

## Flow

```
Mic (Hindi) → STT (Gemini) → LLM (Gemini) → TTS (gTTS Hindi) → Speaker
```

## Components

- Mic: capture speech
- STT (Gemini): Hindi transcription
- LLM (Gemini): brief, polite Hindi replies
- TTS (gTTS): convert reply text to MP3
- App: Python script/Streamlit orchestrates and plays audio

## Data Path

1) Capture mic audio
2) Gemini STT → transcript (hi-IN)
3) Gemini prompt → Hindi response text
4) gTTS → MP3 → play via OS

## Config

- Set `GEMINI_API_KEY` in `.env` or environment
- Internet required for Gemini and gTTS

## Notes

- Insert a validator between STT and LLM to enforce fixed flows if needed
- Keep prompts short; reuse model instance for faster responses

