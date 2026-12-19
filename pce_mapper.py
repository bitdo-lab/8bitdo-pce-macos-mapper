import time
import hid
from Quartz import CGEventCreateKeyboardEvent, CGEventPost, kCGSessionEventTap

VENDOR_ID = 0x0F0D
PRODUCT_ID = 0x0138

KEY_UP     = 126
KEY_DOWN   = 125
KEY_LEFT   = 123
KEY_RIGHT  = 124
KEY_Z      = 6    # I
KEY_X      = 7    # II
KEY_V      = 9    # SELECT
KEY_RETURN = 36   # RUN

held = {k: False for k in (KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT, KEY_Z, KEY_X, KEY_V, KEY_RETURN)}

def set_key(keycode, pressed):
    if pressed and not held[keycode]:
        CGEventPost(kCGSessionEventTap, CGEventCreateKeyboardEvent(None, keycode, True))
        held[keycode] = True
    elif not pressed and held[keycode]:
        CGEventPost(kCGSessionEventTap, CGEventCreateKeyboardEvent(None, keycode, False))
        held[keycode] = False

def find_device():
    for d in hid.enumerate(VENDOR_ID, PRODUCT_ID):
        return d['path']
    return None

def main():
    path = find_device()
    if not path:
        print("PCEngine PAD (0f0d:0138) not found.")
        return

    dev = hid.device()
    dev.open_path(path)
    dev.set_nonblocking(True)
    print("Connected to PCEngine PAD (Quartz mode). Press Ctrl+C to quit.")

    last_report = None
    try:
        while True:
            report = dev.read(64)
            if report and report != last_report:
                last_report = report

                hat = report[2] & 0x0F
                set_key(KEY_UP,    hat in (0, 1, 7))
                set_key(KEY_RIGHT, hat in (1, 2, 3))
                set_key(KEY_DOWN,  hat in (3, 4, 5))
                set_key(KEY_LEFT,  hat in (5, 6, 7))

                b0, b1 = report[0], report[1]
                set_key(KEY_Z,      bool(b0 & 0x02)) # I
                set_key(KEY_X,      bool(b0 & 0x04)) # II
                set_key(KEY_V,      bool(b1 & 0x01)) # SELECT
                set_key(KEY_RETURN, bool(b1 & 0x02)) # RUN
            time.sleep(0.002)
    except KeyboardInterrupt:
        for k in list(held.keys()):
            set_key(k, False)
        dev.close()
        print("\nStopped.")

if __name__ == "__main__":
    main()
