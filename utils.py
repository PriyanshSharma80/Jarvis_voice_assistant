from rapidfuzz import fuzz
from config import engine

def speak(text):

    print("Jarvis:", text)

    engine.say(text)

    engine.runAndWait()
    
def match(command, keyword):

    score = fuzz.partial_ratio(
        command.lower(),
        keyword.lower()
    )

    return score > 70