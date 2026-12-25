# Create a circuit with an external LED that flashes SOS in Morse code.
from machine import Pin
from time import sleep

# Set up the external red LED on GPIO pin 15.
redLed = Pin(15, Pin.OUT)

# Morse code is a communication system that uses short and long signals.
# Short signals are called dots (.) and long signals are called dashes (-).

# SOS is an internationally recognised distress signal.
# It became widely used in maritime communication as a call for help.
# It was adopted as an international distress signal in 1906.

# The SOS signal consists of three dots, three dashes and three dots.
# S = ... (three short signals)
# O = --- (three long signals)
# S = ... (three short signals)

# In Morse code:
# - A dot lasts for 1 time unit.
# - A dash lasts for 3 time units.

# In this program:
# - 0.3 seconds represents 1 time unit (a dot).
# - 0.9 seconds represents 3 time units (a dash).
# - 0.3 seconds is used between individual signals.

# The SOS signal repeats continuously,
# with a 1.5-second pause before starting again.

# Repeat the SOS signal continuously.
while True:

    # S: Three short blinks (dots).
    for _ in range(3):
        redLed.value(1)
        sleep(0.3)
        redLed.value(0)
        sleep(0.3)

    # O: Three long blinks (dashes).
    for _ in range(3):
        redLed.value(1)
        sleep(0.9)
        redLed.value(0)
        sleep(0.3)

    # S: Three short blinks (dots).
    for _ in range(3):
        redLed.value(1)
        sleep(0.3)
        redLed.value(0)
        sleep(0.3)

    # Pause before repeating the SOS signal.
    sleep(1.5)