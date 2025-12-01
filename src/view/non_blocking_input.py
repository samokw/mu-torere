import sys
import os


def non_blocking_input():
    os.set_blocking(sys.stdin.fileno(), False)
    try:
        return sys.stdin.readline()
    except TypeError:
        return None
