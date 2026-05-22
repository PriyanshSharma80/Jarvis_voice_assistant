import speech_recognition as sr
import pyttsx3

r = sr.Recognizer()

r.dynamic_energy_threshold = True
r.energy_threshold = 250
r.pause_threshold = 1.2
r.phrase_threshold = 0.3
r.non_speaking_duration = 0.5

engine = pyttsx3.init()

voices = engine.getProperty('voices')

engine.setProperty('voice', voices[0].id)


engine.setProperty('rate', 175)

open_apps = {}