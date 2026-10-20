import mcp4725_driver as mcp
import tri_signal_generator as sg
import time

amplitude = 3.2
signal_frequency = 10
sampling_frequency = 1000

try:
    dac = mcp.MCP4725(3.290, 0x61, True)

    start_time = time.time()

    while True:
        t = time.time() - start_time

        signal = sg.get_triangle_wave_amplitude(signal_frequency, t)

        voltage = amplitude * signal

        dac.set_voltage(voltage)

        sg.wait_for_sampling_period(sampling_frequency)

finally:
    dac.deinit()