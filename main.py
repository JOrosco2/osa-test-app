from user_io import osa_app_io as io
from plugin_system.plugin_loader import autodetect_devices
from datetime import datetime
import logging
import os
from osa_context import OSAContext
from process.osa_process import Change_OSA_Settings, Capture_OSA_Trace, Automate_OSA_Trace

def setup_logging():
    #setup logging object for printing to console and writing to a log file
    #note: this object is global in nature and after this setup is ready to go
    #      in a future update might need to pass this around to change parameters 
    #setup a file path for the log file
    file_path = "C:\Santec Data\OSA Data"
    timestamp = datetime.now()
    str_date_time = timestamp.strftime("%m%d%Y-%H%M%S%p")
   
    log_file_name = f"OSA - LogFile - {str_date_time}.txt"
    os.makedirs(file_path,exist_ok=True)
    log_path = os.path.join(file_path,log_file_name)
    
    #start some fresh loggers
    for handler in logging.root.handlers[:]:
        logging.root.removeHandler(handler)
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_path,mode='a',encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    logger=logging.getLogger(__name__)
    logging.getLogger("pyvisa").setLevel(logging.WARNING)
    logger.info(f"Started new config session for OSA")
    logger.info(f"Logging to file:{log_file_name}")
    #return the logger
    return logger


#Return the process class for the selected menu item
def get_process(logger,index):
    if index == 1:
        return Change_OSA_Settings(logger)
    if index == 2:
        return Capture_OSA_Trace(logger)
    if index == 3:
        return Automate_OSA_Trace(logger)
    else:
        return None

def main():
    logger = setup_logging()

    ctx = OSAContext(logger)
    ctx.osa = autodetect_devices(package = "osa_plugins",type="osa")
    ctx.osa.connect()
    
    if ctx.osa is not None:
        io.display_splash()

        while True:
            resp = io.display_menu()
            process = get_process(logger,resp)
            if process is None:
                logger.info(f"OSA application complete!")
                break
            process.run(ctx)

    else:
        logger.info(f"ERROR! Unable to connect to OSA. Please check connections and try again!")

if __name__ == "__main__":
    main()