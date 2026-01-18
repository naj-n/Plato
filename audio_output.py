import subprocess
from config import TTS_VOICE, TTS_SPEED

def speak(text):
    if not text:
        return

    subprocess.run([
        "espeak",
        "-v", TTS_VOICE,
        "-s", str(int(175 * TTS_SPEED)),
        text
    ])