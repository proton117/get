import numpy as np
import time

def get_triangle_wave_amplitude(freq, t):
    period = 1 / freq
    position = (t % period) / period
    if position < 0.5:
        return 1 - 2 * position
    else:
        return 2 * position - 1

def wait_for_sampling_period(sampling_frequency):
    time.sleep(1 / sampling_frequency)