from machine import Pin
from time import sleep # from library time import method sleep
myLed = Pin('LED', Pin.OUT)
while True:
    myLed.value(1) # turns the led on
    sleep(.1) # wait for 0.1 seconds
    myLed.value(0) # turns the led off
    sleep(2) # wait for 2 seconds