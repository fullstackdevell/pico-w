from machine import Pin
from time import sleep
# green
led1 = Pin(12, Pin.OUT)
# yellow
led2 = Pin(13, Pin.OUT)
# red
led3 = Pin(14, Pin.OUT)
# blue
led4 = Pin(15, Pin.OUT)



while True:
    #  0
    led1.value(0)
    led2.value(0)
    led3.value(0)
    led4.value(0)
    sleep(1)

    # 1  = 0001
    led1.value(0)
    led2.value(0)
    led3.value(0)
    led4.value(1)
    sleep(1)

    # 2  = 0010
    led1.value(0)
    led2.value(0)
    led3.value(1)
    led4.value(0)
    sleep(1)

    # 3  = 0011
    led1.value(0)
    led2.value(0)
    led3.value(1)
    led4.value(1)
    sleep(1)

    # 4  = 0100
    led1.value(0)
    led2.value(1)
    led3.value(0)
    led4.value(0)
    sleep(1)

    # 5  = 0101
    led1.value(0)
    led2.value(1)
    led3.value(0)
    led4.value(1)
    sleep(1)

    # 6  = 0110
    led1.value(0)
    led2.value(1)
    led3.value(1)
    led4.value(0)
    sleep(1)

    # 7  = 0111
    led1.value(0)
    led2.value(1)
    led3.value(1)
    led4.value(1)
    sleep(1)

    # 8  = 1000
    led1.value(1)
    led2.value(0)
    led3.value(0)
    led4.value(0)
    sleep(1)

    # 9  = 1001
    led1.value(1)
    led2.value(0)
    led3.value(0)
    led4.value(1)
    sleep(1)

    # 10 = 1010
    led1.value(1)
    led2.value(0)
    led3.value(1)
    led4.value(0)
    sleep(1)

    # 11 = 1011
    led1.value(1)
    led2.value(0)
    led3.value(1)
    led4.value(1)
    sleep(1)

    # 12 = 1100
    led1.value(1)
    led2.value(1)
    led3.value(0)
    led4.value(0)
    sleep(1)

    # 13 = 1101
    led1.value(1)
    led2.value(1)
    led3.value(0)
    led4.value(1)
    sleep(1)

    # 14 = 1110
    led1.value(1)
    led2.value(1)
    led3.value(1)
    led4.value(0)
    sleep(1)

    # 15 = 1111
    led1.value(1)
    led2.value(1)
    led3.value(1)
    led4.value(1)
    sleep(2)