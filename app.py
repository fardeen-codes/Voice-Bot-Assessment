import speech_recognition as sr
from gtts import gTTS
import os
import tempfile
import requests
import json
import time
import sys
import subprocess

# -------------------------------
# Gemini API config
GEMINI_API_KEY = "AIzaSyBNonFY1WZtsWLfbtmapUysjw6Quq6pl1s"
GEMINI_API_URL = "https://api.gemini.com/v1/complete"  # replace with actual Gemini endpoint if needed

def query_gemini(prompt, language="hi"):
    """
    Send prompt to Gemini API and get response
    """
    headers = {
        "Authorization": f"Bearer {GEMINI_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "prompt": prompt,
        "max_tokens": 150,
        "language": language
    }
    response = requests.post(GEMINI_API_URL, headers=headers, data=json.dumps(payload))
    if response.status_code == 200:
        return response.json().get("text", "")
    else:
        return "मुझे समझ नहीं आया, कृपया दोबारा कहें।"

# -------------------------------
# Text-to-Speech
def _play_audio(path: str):
    try:
        if os.name == "nt":
            os.startfile(path)  # type: ignore[attr-defined]
        elif sys.platform == "darwin":
            subprocess.run(["open", path], check=False)
        else:
            subprocess.run(["xdg-open", path], check=False)
    except Exception:
        pass

def speak(text, lang="hi"):
    tts = gTTS(text=text, lang=lang)
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
        tts.save(fp.name)
        audio_path = fp.name
    _play_audio(audio_path)

# -------------------------------
# Speech-to-Text
def listen(max_tries: int = 3):
    r = sr.Recognizer()
    r.dynamic_energy_threshold = True
    r.energy_threshold = 300
    for attempt in range(1, max_tries + 1):
        try:
            with sr.Microphone() as source:
                print("बोलीये... (Listening) 🎤")
                r.adjust_for_ambient_noise(source, duration=0.8)
                try:
                    audio = r.listen(source, timeout=5, phrase_time_limit=8)
                except sr.WaitTimeoutError:
                    print("कोई आवाज़ नहीं मिली, दोबारा कोशिश कर रहा हूँ...")
                    continue
        except OSError as e:
            print("माइक्रोफोन उपलब्ध नहीं है या एक्सेस में समस्या है.")
            return ""

        try:
            text = r.recognize_google(audio, language="hi-IN")
            print(f"आपने कहा: {text}")
            return text
        except sr.UnknownValueError:
            print("माफ़ कीजिये, मैं समझ नहीं पाया।")
            continue
        except sr.RequestError:
            print("STT सर्वर में समस्या।")
            return ""
    return ""

# -------------------------------
# Main conversation flow
def main():
    print("🗣️ Hindi Voice Bot - Ola Support Demo")
    time.sleep(1)
    
    # Step 1: Driver speaks
    driver_input = listen()
    
    # Step 2: Bot greets
    bot_reply = "Ola customer support mein aapka swagat hai. Kya yeh aapka registered number hai?"
    print(f"Bot: {bot_reply}")
    speak(bot_reply)
    
    # Step 3: Driver confirms
    driver_input = listen()
    
    # Step 4: Bot checks number
    bot_reply = "Aapka number blocked nahi hai. Sab theek hai."
    print(f"Bot: {bot_reply}")
    speak(bot_reply)
    
    # Step 5: Suggest solution
    bot_reply = "Kripya apna location badal kar phir se rides check kijiye."
    print(f"Bot: {bot_reply}")
    speak(bot_reply)
    
    print("✅ Conversation Ended")

if __name__ == "__main__":
    main()
