from machine import Pin
from time import sleep

# Define the pins for the LEDs
led1 = Pin(17, Pin.OUT)
led2 = Pin(16, Pin.OUT)
led3 = Pin(14, Pin.OUT)
led4 = Pin(15, Pin.OUT)

while True:
    led1.value(0)
    led2.value(1)
    led3.value(0)
    led4.value(0)
    sleep(0.2)

    led1.value(1)
    led2.value(1)
    led3.value(0)
    led4.value(0)
    sleep(0.2)

    led1.value(1)
    led2.value(1)
    led3.value(1)
    led4.value(0)
    sleep(0.2)

    led1.value(1)
    led2.value(1)
    led3.value(1)
    led4.value(1)
    sleep(0.2)

    led1.value(0)
    led2.value(0)
    led3.value(0)
    led4.value(0)
    sleep(0.2)

    led1.value(0)
    led2.value(1)
    led3.value(0)
    led4.value(0)
    sleep(0.2)
    
    led1.value(1)
    led2.value(1)
    led3.value(0)
    led4.value(0)
    sleep(0.2)
    
    led1.value(1)
    led2.value(1)
    led3.value(1)
    led4.value(0)
    sleep(0.2)
    
    led1.value(1)
    led2.value(1)
    led3.value(1)
    led4.value(1)
    sleep(0.2)
    
    led1.value(0)
    led2.value(0)
    led3.value(0)
    led4.value(0)
    sleep(0.2)

    led1.value(0)
    led2.value(1)
    led3.value(0)
    led4.value(1)
    sleep(0.2)
    
    led1.value(1)
    led2.value(0)
    led3.value(1)
    led4.value(0)
    sleep(0.2)
    
    led1.value(0)
    led2.value(0)
    led3.value(0)
    led4.value(0)
    sleep(0.2)
    
    led1.value(1)
    led2.value(1)
    led3.value(1)
    led4.value(1)
    sleep(0.2)
    
    led1.value(0)
    led2.value(0)
    led3.value(0)
    led4.value(0)
    sleep(0.2)

    led1.value(1)
    led2.value(0)
    led3.value(1)
    led4.value(0)
    sleep(0.2)

    led1.value(0)
    led2.value(1)
    led3.value(0)
    led4.value(1)
    sleep(0.2)

    led1.value(0)
    led2.value(0)
    led3.value(0)
    led4.value(0)
    sleep(0.2)