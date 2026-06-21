from bot_logic import speak, get_response, normalize_text
import speech_recognition as sr

# ==================================================
# SPEECH RECOGNITION
# ==================================================
recognizer = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.4)
        print("🎤 Listening...")
        try:
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio)
            print("🗣 You:", text)
            return text.lower()
        except:
            return ""

# ==================================================
# MAIN LOOP
# ==================================================
WAKE_WORD = "make robot"
speak("Make Robot is online. Say make robot to activate me.")

while True:
    text = listen()
    if not text or WAKE_WORD not in text:
        continue

    speak("Yes. I am listening.")

    while True:
        command = listen()
        if not command: continue

        response = get_response(command)
        if response == "EXIT":
            speak("Session ended. Goodbye.")
            break

        speak(response)