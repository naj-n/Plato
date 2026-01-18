import sounddevice as sd
import numpy as np
from config import SAMPLE_RATE, CHANNELS, RECORD_SECONDS

def record_audio():
    recording = sd.rec(
        int(RECORD_SECONDS * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype="int16"
    )
    sd.wait()
    return recording.flatten()