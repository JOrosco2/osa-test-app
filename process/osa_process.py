import logging
import pandas as pd
from user_io import osa_app_io as io
from osa_context import OSAContext
from datetime import datetime
import os
import time

class Base_OSA_Process():
    def __init__(self,logger):
        self.logger = logger

    def run(self,ctx):
        raise NotImplementedError
    
#Display the current OSA settings and give the user a chance
#to change them.
class Change_OSA_Settings(Base_OSA_Process):
    def run(self,ctx: OSAContext):
        while True:
            settings_dict = self._create_settings_dict(ctx.osa)
            io.display_osa_settings(settings_dict)
            index, resp = io.update_settings_io()

            #Update the appropiate setting based on index
            if index == 1:
                ctx.osa.set_start_wvl(resp)
            elif index == 2:
                ctx.osa.set_stop_wvl(resp)
            elif index == 3:
                ctx.osa.set_num_points(int(resp))
            elif index == 4:
                print(f"\n")
                self.logger.info(f"Sweep type is set to single, this cannot be changed.")
                input(f"Press ENTER to continue")
            elif index == 5: #User done changing parameters
                return 1

    #Read the settings from the osa device and create the dictionary for the user io
    def _create_settings_dict(self,osa=None):
        settings_dict = {
            "start_wavelength":osa.get_start_wvl(),
            "stop_wavelength":osa.get_stop_wvl(),
            "num_points":osa.get_num_points(),
            "sweep_type":osa.get_sweep_mode()
        }
        return settings_dict
    
#Capture the OSA trace, save it to a csv file. Perform an automeasure, then get the trace
class Capture_OSA_Trace(Base_OSA_Process):
    def run(self,ctx: OSAContext):
        print(f"\n*************************************")
        self.logger.info(f"Running OSA Trace Process")
        print(f"\n*************************************")

        #ctx.osa.auto_measure()
        ctx.osa.start_sweep()
        wavelengths,powers = ctx.osa.get_trace_data()

        #Setup data file path
        default_path = "C:\Santec Data\OSA Data"
        timestamp = datetime.now()
        str_date_time = timestamp.strftime("%m%d%Y-%H%M%S%p")
   
        data_file_name = f"OSA - Trace - {str_date_time}.csv"
        os.makedirs(default_path,exist_ok=True)
        data_file_path = os.path.join(default_path,data_file_name)

        df = pd.DataFrame({
            "Wavelength (nm)": wavelengths,
            "Optical Power (dBm)":powers
        })

        df.to_csv(data_file_path,index=False)

        self.logger.info(f"OSA trace saved to {data_file_path}")

#Automate the osa scan process, prompt the user for a delay and take an osa scan after the delay elapses
class Automate_OSA_Trace(Base_OSA_Process):
    def run(self,ctx: OSAContext):
        print(f"\n***************************************************************")
        self.logger.info(f"Running Automate OSA Trace Process")
        print(f"***************************************************************")

        delay = 0.0
        scan_cls = Capture_OSA_Trace(self.logger)

        while True:
            try:
                delay = float(input(f"Please enter the time between scans (in seconds): "))
            except ValueError:
                self.logger.info(f"Error! Invalid input please try again!")
            if delay < 0.0:
                self.logger.info(f"Error! Please enter a positive delay value!")
            else:
                break
        
        #Take an OSA snapshot after delay seconds, until the user exits (ctrl + C)
        while True:
            try:
                scan_cls.run(ctx)

                time.sleep(delay)
            except KeyboardInterrupt:
                self.logger.info(f"Automate OSA Scan stopped!")
                break