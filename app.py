from flask import Flask, render_template, request
import speech_recognition as sr
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    hindi_text = ""
    english_text = ""
    status = ""
    error = ""

    if request.method == "POST":
        action = request.form.get("action")
        recognizer = sr.Recognizer()

        if action == "start":
            try:
                status = "Recording... Speak in Hindi"

                with sr.Microphone() as source:
                    recognizer.adjust_for_ambient_noise(source, duration=1)

                    # Listen with timeout + phrase limit
                    audio = recognizer.listen(
                        source,
                        timeout=10,
                        phrase_time_limit=6
                    )

                hindi_text = recognizer.recognize_google(audio, language="hi-IN")
                english_text = GoogleTranslator(
                    source='hi',
                    target='en'
                ).translate(hindi_text)

                status = "Recording Stopped"

            except sr.WaitTimeoutError:
                error = "No speech detected (timeout)"
            except sr.UnknownValueError:
                error = "Could not understand audio"
            except Exception as e:
                error = str(e)

    return render_template(
        "index.html",
        hindi_text=hindi_text,
        english_text=english_text,
        status=status,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
