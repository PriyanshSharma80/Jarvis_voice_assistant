from config import r
from utils import speak
from commands import processCommand
import speech_recognition as sr

if __name__ == "__main__":

    speak("Hello Priyansh")

    while True:

        try:

            with sr.Microphone() as source:

                print("\nListening...")

                r.adjust_for_ambient_noise(source, duration=1)

                audio = r.listen(source, timeout=5, phrase_time_limit=8)

            text = r.recognize_google(audio, language="en-IN").lower()

            print("Recognized:", text)

            if "jarvis" in text:

                command = text.replace("jarvis", "").strip()

                if command == "":

                    speak("Yes")

                else:

                    processCommand(command)

        except sr.WaitTimeoutError:

            print("Waiting for command...")

        except sr.UnknownValueError:

            print("Could not understand audio")

        except Exception as e:

            print("Error:", e)