import time
import vgamepad as vg

gamepad = vg.VX360Gamepad()

print("Virtual Xbox controller is ACTIVE")
print("Open joy.cpl now")
print("Press Ctrl+C to stop")

while True:
    gamepad.left_joystick(x_value=0, y_value=0)
    gamepad.right_trigger(value=255)
    gamepad.update()
    time.sleep(0.1)