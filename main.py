import time
import RPi.GPIO as GPIO

from gpio_switch import setup_switch, is_switch_on
from audio_input import record_audio
from audio_output import speak
from dialogue import decide_response
from utils import safe_print

def fake_transcription(audio):
    # Placeholder for now
    return ""

def main():
    setup_switch()
    safe_print("Plato ready.")

    try:
        while True:
            if is_switch_on():
                safe_print("Listening...")
                audio = record_audio()
                transcript = fake_transcription(audio)

                response = decide_response(transcript)

                if response:
                    speak(response)
                else:
                    safe_print("Silence preferred.")

            time.sleep(0.5)

    except KeyboardInterrupt:
        GPIO.cleanup()

if __name__ == "__main__":
    main()