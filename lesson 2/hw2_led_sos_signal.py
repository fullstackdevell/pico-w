# Create a circuit with an external LED that blinks sos.

# Morse code uses time units:
# - A short signal (dot) lasts for 1 unit.
# - A long signal (dash) lasts for 3 units.
# - The pause between signals is 1 unit.
# - The pause between letters is 3 units.
# - The pause between words is 7 units.

# In this program:
# - 0.3 seconds is used as the short unit.
# - 0.6 seconds is used for the long signal.
# - The SOS pattern is repeated continuously.

# s - 3 short
# o - 3 long
# s - 3 short

from machine import Pin
from time import sleep

redLed = Pin(15, Pin.OUT)

while True:

    # S part: 3 short blinks
    for _ in range(3):
        redLed.value(1)  # LED on
        sleep(0.3)       # Short blink
        redLed.value(0)  # LED off
        sleep(0.3)       # Short pause

    # O part: 3 long blinks
    for _ in range(3):
        redLed.value(1)  # LED on
        sleep(0.6)       # Long blink
        redLed.value(0)  # LED off
        sleep(0.6)       # Long pause

    # S part: 3 short blinks
    for _ in range(3):
        redLed.value(1)  # LED on
        sleep(0.3)       # Short blink
        redLed.value(0)  # LED off
        sleep(0.3)       # Short pause

    # Wait before repeating the entire SOS signal
    sleep(2)