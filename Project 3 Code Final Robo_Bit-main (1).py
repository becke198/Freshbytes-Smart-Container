from microbit import *
import radio

radio.config(group=5)
radio.on()

while True:
    if button_a.is_pressed() and button_b.is_pressed():
        radio.send("AB")
        display.show(Image.YES)
        sleep(500)
    elif button_a.is_pressed():
        radio.send("A")
        display.show(Image.YES)
        sleep(500)
    elif button_b.is_pressed():
        radio.send("B")
        display.show(Image.YES)
        sleep(500)
    display.clear()
    sleep(100)