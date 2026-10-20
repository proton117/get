import r2r_dac as r2r
import tri_signal_generator as sg
import time

amplitude = 3.183
signal_frequency = 10
sampling_frequency = 1000

try:
    dac = r2r.R2R_dac([16, 20, 21, 25, 26, 17, 27, 22], 3.183, True)

    start_time = time.time()

    while True:
        t = time.time() - start_time

        signal = sg.get_triangle_wave_amplitude(signal_frequency, t)

        voltage = amplitude * signal

        dac.set_voltage(voltage)

        sg.wait_for_sampling_period(sampling_frequency)

finally:
    dac.deinit()