import speech_recognition as sr
def speech_to_text(audio_path):

    if audio_path is None:
        return "Please record or upload an audio file."

    recognizer = sr.Recognizer()

    try:
        with sr.AudioFile(audio_path) as source:
            print("Reading audio...")
            audio = recognizer.record(source)

        text = recognizer.recognize_google(audio)

        print("Transcription:", text)
        return text

    except sr.UnknownValueError:
        return "Speech not understood."

    except sr.RequestError as e:
        return f"Google Speech Recognition API Error: {e}"

    except (ValueError, OSError) as e:
        return f"Audio file error: {e}"