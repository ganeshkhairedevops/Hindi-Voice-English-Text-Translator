import speech_recognition as sr
from deep_translator import GoogleTranslator

def hindi_voice_to_english():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Please speak in Hindi...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        # Speech to Hindi text
        hindi_text = recognizer.recognize_google(audio, language="hi-IN")
        print("\n📝 Hindi Text:")
        print(hindi_text)

        # Translate Hindi to English
        english_text = GoogleTranslator(source='hi', target='en').translate(hindi_text)
        print("\n🌍 English Translation:")
        print(english_text)

    except sr.UnknownValueError:
        print("❌ Could not understand audio")
    except sr.RequestError:
        print("❌ Speech Recognition service error")
    except Exception as e:
        print("❌ Error:", e)

if __name__ == "__main__":
    hindi_voice_to_english()
