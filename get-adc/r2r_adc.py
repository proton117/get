import RPi.GPIO as GPIO
import time

class R2R_ADC:
    def __init__(self, dynamic_range, compare_time = 0.01, verbose = False):
        self.dynamic_range = dynamic_range
        self.verbose = verbose
        self.compare_time = compare_time

        self.bits_gpio = [26, 20, 19, 16, 13, 12, 25, 11]
        self.comp_gpio = 21

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.bits_gpio, GPIO.OUT, initial = 0)
        GPIO.setup(self.comp_gpio, GPIO.IN)

    def number_to_dac(self, number):
        for i in range(8):
            bit = (number >> i) & 1
            GPIO.output(self.bits_gpio[7-i], bit)

    def sequential_counting_adc(self):
        for number in range(256):
            self.number_to_dac(number)
            time.sleep(self.compare_time)

            if GPIO.input(self.comp_gpio) == 1:
                if self.verbose:
                    print("ADC value: ", number)
                return number

        return 255

    def get_sc_voltage(self):
        number = self.sequential_counting_adc()
        voltage = number * self.dynamic_range / 255

        if self.verbose:
            print("Voltage:", voltage, "V")

        return voltage

    def __del__(self):
        GPIO.output(self.bits_gpio, 0)
        GPIO.cleanup()

try:
    adc = R2R_ADC(dynamic_range=3.3)

    while True:
        voltage = adc.get_sc_voltage()
        print("Voltage:", voltage, "V")

except KeyboardInterrupt:
    pass

finally:
    GPIO.output(adc.bits_gpio, 0)
    GPIO.cleanup()
