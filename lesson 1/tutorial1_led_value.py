from machine import Pin # from library machine import method Pin
myLed = Pin('LED', Pin.OUT) # led object, OUT means sending data to pin
myLed.value(1) # turns the led on
myLed.value(0) # turns the led off