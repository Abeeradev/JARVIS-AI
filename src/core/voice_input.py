
import speech_recognition as sr


def listen(timeout=5, phrase_time_limit=7) -> str:
    """Listen and convert speech into text."""

    recognizer = sr.Recognizer()
    recognizer.pause_threshold = 0.8

    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)

            try:
                audio = recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )

                return recognizer.recognize_google(
                    audio,
                    language="en-US"
                ).strip()

            except sr.WaitTimeoutError:
                return "silence_timeout"

            except sr.UnknownValueError:
                return ""

            except sr.RequestError:
                return "speech_service_error"

    except OSError as error:
        print(f"Microphone error: {error}")
        return "microphone_error"
