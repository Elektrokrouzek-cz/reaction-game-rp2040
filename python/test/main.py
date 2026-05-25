import tm1637
from machine import Pin, PWM

tm = tm1637.TM1637(clk=Pin(5), dio=Pin(4))
led_yellow = Pin(0, Pin.OUT)
led_red = Pin(1, Pin.OUT)
led_blue = Pin(2, Pin.OUT)
led_green = Pin(3, Pin.OUT)
buzzer = PWM(Pin(28))

btn_yellow = Pin(27, Pin.IN, Pin.PULL_UP)
btn_red = Pin(26, Pin.IN, Pin.PULL_UP)
btn_blue = Pin(15, Pin.IN, Pin.PULL_UP)
btn_green = Pin(14, Pin.IN, Pin.PULL_UP)


led_yellow.value(1)
led_red.value(1)
led_blue.value(1)
led_green.value(1)
tm.show('1234')


buzzer.freq(500)
buzzer.duty_u16(0)

while True:
    tone = 0
    if btn_yellow.value() == 0:
        led_yellow.value(0)
        tone = 1
    else:
        led_yellow.value(1)
    if btn_red.value() == 0:
        led_red.value(0)
        tone = 2
    else:
        led_red.value(1)
    if btn_blue.value() == 0:
        led_blue.value(0)
        tone = 3
    else:
        led_blue.value(1)
    if btn_green.value() == 0:
        led_green.value(0)
        tone = 4
    else:
        led_green.value(1)
        

    if tone == 0:
        buzzer.duty_u16(0)
    elif tone == 1:
        buzzer.freq(2000)
        buzzer.duty_u16(32768)
    elif tone == 2:
        buzzer.freq(2500)
        buzzer.duty_u16(32768)
    elif tone == 3:
        buzzer.freq(3000)
        buzzer.duty_u16(32768)
    elif tone == 4:
        buzzer.freq(4000)
        buzzer.duty_u16(32768)
        