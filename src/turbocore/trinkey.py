import atexit
import time
from functools import cache
from serial import Serial
from serial.tools import list_ports

# NOTE(mabay): Format -> <VENDOR_ID>:<PRODUCT_ID>
ADAFRUIT_VID = 0x239A
TRINKEY_PID = 0x8156


def find_trinkey(vid=ADAFRUIT_VID, pid=TRINKEY_PID) -> str:
    for port in list_ports.comports():
        if port.vid == vid and port.pid == pid:
            return port.device
    raise RuntimeError("Trinkey not found")


def set_led(trinkey: Serial, r: int, g: int, b: int, target="all", brightness=0.5) -> None:
    """
    Format: `{index|"all"} [0-255] [0-255] [0-255] [0.0-1.0]`
    """

    if not trinkey.is_open:
        trinkey.open()

    # TODO(mabay): Validate target is either an integer less than 8 or "all"
    trinkey.write(f"{target} {r} {g} {b} {brightness}\n".encode())


def reset(trinkey: Serial) -> None:
    set_led(trinkey, 0, 0, 0)


@cache
def get_default_trinkey(timeout: float = 1, **kwargs) -> Serial:
    trinkey = Serial(find_trinkey(), timeout=timeout, **kwargs)
    atexit.register(trinkey.close)
    return trinkey


def restart(trinkey: Serial) -> None:
    trinkey.write(b"\x03")
    time.sleep(0.5)
    trinkey.write(b"\x04")
    time.sleep(3)
