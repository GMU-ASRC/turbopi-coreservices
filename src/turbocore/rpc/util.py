def fmap(x, in_min, in_max, out_min, out_max):
    """
    Given a set of ranges, remap x to a new set of ranges.

    Converted to Python from Arduino's Map() function.
    """
    return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min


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
