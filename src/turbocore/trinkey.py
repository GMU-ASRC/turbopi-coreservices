from serial import Serial
import time
import serial
from serial.tools import list_ports

# NOTE(mabay): Format -> <VENDOR_ID>:<PRODUCT_ID>
ADAFRUIT_VID = 0x239A
TRINKEY_PID = 0x8156


def find_trinkey(vid=ADAFRUIT_VID, pid=TRINKEY_PID) -> str:
    for port in list_ports.comports():
        if port.vid == ADAFRUIT_VID and port.pid == TRINKEY_PID:
            return port.device
    raise RuntimeError("Trinkey not found")


def set_led(trinkey: Serial, r: int, g: int, b: int, target: str = "all") -> None:
    """
    Format: `{index|"all"} [0-255] [0-255] [0-255]`
    """

    if not trinkey.is_open:
        trinkey.open()

    # TODO(mabay): Validate target is either an integer less than 8 or "all"
    trinkey.write(f"{target} {r} {g} {b}\n".encode())


def get_default_trinkey(*args, **kwargs) -> str:
    return serial.Serial(find_trinkey(), *args, timeout=1, **kwargs)
