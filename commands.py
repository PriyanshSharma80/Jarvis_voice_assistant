import webbrowser
import pyautogui
import subprocess
import songs

from utils import speak, match
from config import open_apps

def processCommand(c):

    c = c.lower().strip()

    print("Processing:", c)

    if match(c, "open google"):

        speak("Opening Google")

        webbrowser.open(
            "https://google.com"
        )

    elif any(x in c for x in [
    "open linkedin", "linkedin", "open social media", "social media"]):
        speak("Opening LinkedIn")
        webbrowser.open(
            "https://www.linkedin.com/in/priyansh-sharma-b04902320"
        )
        
    elif "open github" in c:

        speak("Opening GitHub")

        webbrowser.open(
            "https://github.com/PriyanshSharma80"
        )

    elif c.startswith("play"):

        try:

            song = c.replace("play", "").strip()

            link = songs.music[song]

            speak(f"Playing {song}")

            webbrowser.open(link)

        except:

            speak("Song not found")

    elif "search on youtube" in c:

        query = c.replace("search on youtube", "").strip()

        speak(f"Searching {query} on YouTube")

        webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
        
    elif "search" in c:

        query = c.replace("search", "").strip()

        speak(f"Searching {query} on Google")

        webbrowser.open(f"https://www.google.com/search?q={query}")

    elif "notepad" in c:

        if "close" in c:

            subprocess.run("taskkill /f /im notepad.exe", shell=True)

            speak("Closing Notepad")

        else:

            open_apps["notepad"] = subprocess.Popen("notepad.exe")

            speak("Opening Notepad")

    elif "calculator" in c:

        if "close" in c:

            subprocess.run("taskkill /f /im CalculatorApp.exe", shell=True)

            speak("Closing Calculator")

        else:

            open_apps["calculator"] = subprocess.Popen("calc.exe")

            speak("Opening Calculator")

    elif "camera" in c:

        if "close" in c:

            subprocess.run("taskkill /f /im WindowsCamera.exe", shell=True)

            speak("Closing Camera")

        else:
            subprocess.Popen("start microsoft.windows.camera:", shell=True)

            speak("Opening Camera")

    elif ("pause" in c or "stop video" in c):

        pyautogui.press("space")

        speak("Paused")

    elif ("resume" in c or "play video" in c):

        pyautogui.press("space")

        speak("Resuming")

    elif ( "fullscreen" in c or "full screen" in c):

        pyautogui.press("f")

        speak("Fullscreen mode")
    
    elif ("youtube" in c and "search" not in c):

        speak("Opening YouTube")

        webbrowser.open("https://www.youtube.com")

    else:

        speak("Sorry, I did not understand")