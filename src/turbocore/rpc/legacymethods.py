from itertools import batched

from jsonrpc import dispatcher

from rasadapter4 import motors, servos, chassis, front_sonar, battery

from .util import fmap


rpc_param_num_err = "E01 - Invalid number of parameter!"
rpc_param_err = "E02 - Invalid parameter!"
rpc_runtime_err = "E03 - Operation failed!"
rpc_timeout_err = "E04 - Operation timeout!"
rpc_not_callable_err = "E05 - Not callable"


def handle_generic_error(func):
    def wrapper(*args, **kwargs):
        try:
            ret = func(*args, **kwargs)
            if ret is None:
                return (True, (), func.__name__)
            else:
                return ret
        except Exception as e:
            print('error3:', e)
            return (False, rpc_runtime_err, func.__name__)
    wrapper.__name__ = func.__name__
    return wrapper


@dispatcher.add_method
@handle_generic_error
def SetPWMServo(use_times, servos_num, *data):
    args = [
        (servo, int(fmap(pulse, 90, -90, 500, 2500)))
        for servo, pulse in batched(data, n=2)
    ]
    for servo, pulse in args:
        servos[servo].set_pulse(pulse, use_time=use_times)


@dispatcher.add_method
@handle_generic_error
def SetMovementAngle(angle):
    if angle == -1:
        chassis.set_velocity(0, 90, 0)

    else:
        chassis.set_velocity(70, angle, 0)


@dispatcher.add_method
def SetBrushMotor(*args, **kwargs):
    if 0 != (len(args) % 2) or not 1 < len(args) < 9:
        return (False, rpc_param_num_err, 'SetBrushMotor')
    speeds = {motor_idx - 1: speed  # remap motors from 1-indexed to 0-indexed
              for motor_idx, speed in batched(args, n=2)}
    if not all(idx in range(4) for idx in speeds):  # check indices valid
        return (False, rpc_param_err, 'SetBrushMotor')
    motors.speedsdict = speeds  # send speeds to motor controller


@dispatcher.add_method
@handle_generic_error
def GetSonarDistance():
    return (True, front_sonar.distance, 'GetSonarDistance')


@dispatcher.add_method
@handle_generic_error
def GetBatteryVoltage():
    return (True, battery.voltage, 'GetBatteryVoltage')


@dispatcher.add_method
@handle_generic_error
def SetSonarRGBMode(mode=0):
    front_sonar.set_rgb_mode(mode)
    return (True, (mode,), 'SetSonarRGBMode')


@dispatcher.add_method
def SetSonarRGB(index, r, g, b):
    global HWSONAR
    rgb = r << 16 + g << 8 + b
    if index == 0:
        front_sonar.fill_color(rgb)
    else:
        front_sonar.set_pixel_color(index, rgb)
    return (True, (r, g, b), 'SetSonarRGB')


@dispatcher.add_method
def SetSonarRGBBreathCycle(index, color, cycle):
    front_sonar.write_breath_register
    return (True, (index, color, cycle), 'SetSonarRGBBreathCycle')


@dispatcher.add_method
def SetSonarRGBStartSymphony():
    front_sonar.breath()
    return (True, (), 'SetSonarRGBStartSymphony')
