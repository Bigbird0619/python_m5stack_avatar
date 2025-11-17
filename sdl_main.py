# Converted from sdl_main.cpp (C++) to Python.
# Purpose:
# - Provide a simple main loop that calls setup() once and repeatedly calls loop()
#   until a 'running' flag is cleared or KeyboardInterrupt is received.

import time
from typing import Callable

# Import user-defined setup/loop if they are placed in main.py or elsewhere.
try:
    from main import setup as user_setup, loop as user_loop, Avatar
except Exception:
    user_setup = None
    user_loop = None
    Avatar = None


def user_func(running_flag: dict):
    """
    The function expected by an SDL-like main wrapper.
    running_flag is a dict with key 'running' (mutable) so caller can set it False.
    """
    if user_setup is None or user_loop is None or Avatar is None:
        raise RuntimeError("Required user functions (setup/loop) or Avatar class are not available.")

    avatar_inst = Avatar()
    user_setup(avatar_inst)

    # The original C++ SDL main used a boolean pointer to control the loop.
    # We emulate the same: keep looping while running_flag['running'] is True.
    try:
        while running_flag.get("running", True):
            # Call the user's loop once per iteration. Note: user's loop may itself block or loop;
            # here we call it expecting it performs a single iteration (like Arduino loop()).
            user_loop(avatar_inst, poll_interval=0.1)
            time.sleep(0.01)
    except KeyboardInterrupt:
        running_flag["running"] = False
        return 0
    return 0


def main():
    running = {"running": True}
    try:
        user_func(running)
    except Exception as e:
        print("Error in SDL-style main:", e)


if __name__ == "__main__":
    main()