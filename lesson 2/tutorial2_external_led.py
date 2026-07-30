from machine import Pin

redLED = Pin(15, Pin.OUT)
redLED.value(1)
redLED.value(0)