import speech_recognition as sr
import time

def record_answer(timeout=15, phrase_time_limit=60):
    r = sr.Recognizer()

    r.pause_threshold = 1.2
    r.non_speaking_duration = 0.8
    r.dynamic_energy_threshold = False
    r.energy_threshold = 300

    try:
        with sr.Microphone() as source:
            print("Speak now...")
            r.adjust_for_ambient_noise(source, duration=0.7)

            audio = r.listen(
                source,
                timeout=timeout,
                phrase_time_limit=phrase_time_limit
            )
    except sr.WaitTimeoutError:
        print("No speech detected.")
        return ""

    time.sleep(0.8)

    try:
        text = r.recognize_google(audio)
        print("You said:", text)
        return text
    except:
        print("Could not understand.")
        return ""
