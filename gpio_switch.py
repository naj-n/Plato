import RPi.GPIO as GPIO
from config import GPIO_SWITCH

def setup_switch():
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(GPIO_SWITCH, GPIO.IN, pull_up_down=GPIO.PUD_UP)

def is_switch_on():
    return GPIO.input(GPIO_SWITCH) == GPIO.LOW