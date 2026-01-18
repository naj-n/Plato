# config.py
# Centralised configuration so fixes happen in ONE place

# GPIO
GPIO_SWITCH = 4  # Pin 7

# I2S Microphone (INMP441)
I2S_BCLK = 24   # Pin 18
I2S_LRCLK = 5   # Pin 29
I2S_DIN = 20    # Pin 38

# Audio
SAMPLE_RATE = 16000
CHANNELS = 1
RECORD_SECONDS = 5

# TTS
TTS_VOICE = "en-GB"
TTS_GENDER = "female"
TTS_SPEED = 0.9

# Behaviour
SILENCE_ON_UNCERTAINTY = True
ALLOW_BACKGROUND_LISTENING = True
DO_NOT_INTERRUPT_SPEECH = True
