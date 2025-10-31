# osa_plugins/dummy_osa.py
from plugin_system.base_device import OSAInterface
from dataclasses import dataclass
import random
import time

plugin_info = {
    "name": "Dummy OSA",
    "type": "osa",
    "class": "DummyOSA"
}

@dataclass
class OSASettings:
    start_wavelength: float = 1500.0
    stop_wavelength: float = 1600.0
    num_points: int = 101
    trigger_type: str = "continuous"

class DummyOSA(OSAInterface):
    @classmethod
    def can_connect(cls):
        # Always "find" a resource called DummyOSA
        return ("DummyOSA", None)

    def __init__(self, inst=None):
        self.inst = inst
        self.settings = OSASettings()

    def connect(self):
        print("[DummyOSA] Simulated connect")
        # Simulate reading settings
        return True

    def set_start_wvl(self, start_wvl: float):
        self.settings.start_wavelength = start_wvl

    def get_start_wvl(self):
        return self.settings.start_wavelength

    def set_stop_wvl(self, stop_wvl: float):
        self.settings.stop_wavelength = stop_wvl

    def get_stop_wvl(self):
        return self.settings.stop_wavelength

    def set_num_points(self, num_points: int):
        self.settings.num_points = num_points

    def get_num_points(self):
        return self.settings.num_points

    def set_sweep_mode(self, mode: int):
        self.settings.trigger_type = "continuous" if mode else "single"

    def get_sweep_mode(self):
        return self.settings.trigger_type

    def start_sweep(self):
        print("[DummyOSA] Starting sweep...")
        time.sleep(0.5)
        print("[DummyOSA] Sweep complete.")
        return 1
    
    def auto_measure(self):
        print(f"[DummyOSA] Starting Automeasure...")
        time.sleep(2.5)
        print(f"[DummyOSA] Automeasure Complete.")
        return 1

    def get_trace_data(self, trace: int = 0):
        # Generate fake data
        step = (self.settings.stop_wavelength - self.settings.start_wavelength) / (self.settings.num_points - 1)
        wavelengths = [
            self.settings.start_wavelength + i * step
            for i in range(self.settings.num_points)
        ]
        powers = [random.uniform(-60, -10) for _ in wavelengths]
        return wavelengths, powers
