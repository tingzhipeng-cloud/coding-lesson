se_counter = 0

def on_gesture_shake():
    global se_counter
    se_counter += 1
    basic.clear_screen()
    basic.show_number(se_counter)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

def on_forever():
    global se_counter
    se_counter = 0
basic.forever(on_forever)
