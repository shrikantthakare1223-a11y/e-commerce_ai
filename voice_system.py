import speech_recognition as sr
import pyttsx3
import threading

def _speak_thread(text):
    try:
        import pythoncom
        pythoncom.CoInitialize() 
    except ImportError:
        pass
        
    engine = pyttsx3.init()
    engine.setProperty('rate', 170)
    engine.say(text)
    engine.runAndWait()

def speak(text):
    print("🤖 CREVA:", text)
    t = threading.Thread(target=_speak_thread, args=(text,))
    t.start()
    t.join() 

def listen(lang="en-IN"):
    r = sr.Recognizer()
    
    # बदल १: Threshold १५० केला आहे (खूप बारीक आवाज पण कॅच करेल)
    r.energy_threshold = 300
    
    # बदल २: Dynamic Threshold बंद केला (जेणेकरून तो स्वतःहून तुझा आवाज ब्लॉक करणार नाही)
    r.dynamic_energy_threshold = False 
    
    # बदल ३: बोलताना तू २ सेकंद थांबलास तरी माईक कट होणार नाही
    r.pause_threshold = 2.0 

    with sr.Microphone() as source:
        print("🎤 Microphone is ON... (Speak NOW!)") 
        try:
            # १० सेकंदांचा पूर्ण वेळ दिला आहे
            audio = r.listen(source, timeout=10, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            print("⚠️ Timeout: No sound detected. (माईकला काहीच ऐकू आलं नाही)")
            return ""

    try:
        print("⏳ Recognizing...")
        text = r.recognize_google(audio, language=lang)
        print("👤 User:", text)
        return text.lower()
    except sr.UnknownValueError:
        print("⚠️ Error: Google API could not understand the audio. (आवाज स्पष्ट नव्हता)")
        return ""
    except sr.RequestError as e:
        print(f"⚠️ Error: Internet issue. ({e})")
        return ""
    except Exception as e:
        print(f"⚠️ Unexpected Error: {e}")
        return ""