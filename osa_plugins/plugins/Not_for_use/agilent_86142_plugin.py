from plugin_system.base_device import OSAInterface
from dataclasses import dataclass
import pyvisa

plugin_info = {
    "name": "Agilent 86142 OSA",
    "type": "osa",
    "class": "OSA_86142"
}

@dataclass
class OSASettings:
    start_wavelength: float = None
    stop_wavelength: float = None
    num_points: float = None
    trigger_type: str = None

class OSA_86142(OSAInterface):
    @classmethod
    def can_connect(cls):
        rm = pyvisa.ResourceManager()
        res = rm.list_resources()
        for i in res:
            try:
                print(f"Trying resource: {i}")
                inst = rm.open_resource(i)
                idn = inst.query("*IDN?")
                if "86142" in idn:
                    inst.timeout = 30000
                    return (i, inst)
            except:
                continue
        return None
    
    def __init__(self, inst):
        self.inst = inst
        self.settings = OSASettings()

    def connect(self):
        #self.inst.write("*RST")
        #Read current settings from OSA
        self.settings.start_wavelength = self.get_start_wvl()
        self.settings.stop_wavelength = self.get_stop_wvl()
        self.settings.num_points = self.get_num_points()
        self.settings.trigger_type = self.get_sweep_mode()

    def set_start_wvl(self,start_wvl:float):
        self.inst.write(f"SENS:WAV:STAR {start_wvl}nm")
    
    def get_start_wvl(self):
        return self.inst.query(f"SENS:WAV:STAR?")
    
    def set_stop_wvl(self,stop_wvl:float):
        self.inst.write(f"SENS:WAV:STOP {stop_wvl}nm")
    
    def get_stop_wvl(self):
        return self.inst.query(f"SENS:WAV:STOP?")
    
    def get_num_points(self):
        return self.inst.query(f"SENS:SWE:POIN?")
    
    def set_num_points(self,num_points:int):
        self.inst.write(f"SENS:SWE:POIN {num_points}")

    #Sets continuous mode to 0: Off 1: On
    def set_sweep_mode(self, mode: int):
        self.inst.write(f"INIT:CONT {mode}")

    def get_sweep_mode(self):
        return self.inst.query(f"INIT:CONT?")
    
    #Starts a scan, waits until the scan is done and returns a 1
    def start_sweep(self):
        return self.inst.query(f"INIT:IMM;*opc?")
    
    def auto_measure(self):
        self.inst.write(f"DISP:TRAC:ALL:AUTO")

    def get_trace_data(self, trace = 0):
        wvl = []
        #Set the output format to ASCII data
        self.inst.write(f"FORM ASCii")
        tr = "TRA" if trace == 0 else "TRB"
        #Query for the trace data
        trace_str = self.inst.query(f"TRAC:DATA:Y? {tr}")
        #Transform the trace string reply into a power array
        pow = trace_str.split(",")
        #Calcualte the wavelengths from the start/stop + number of points
        for i in range(len(pow)):
            wvl.append(float(self.settings.start_wavelength + i * ((self.settings.stop_wavelength - self.settings.start_wavelength) / self.settings.num_points)))
        return wvl,pow
