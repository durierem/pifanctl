import time

import gpiozero
import pifanctl.profile as profile
import pifanctl.temperature as temperature

class Fan(gpiozero.PWMOutputDevice):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.profile = profile.Default()

    def adjust(self, temp: float) -> None:
        self.value = self.profile(temp)

    def auto(self):
        while(True):
            __temp = temperature.read()
            self.adjust(__temp)
            #print(f"temp={__temp} value={self.value}")
            time.sleep(self.profile.delay)
