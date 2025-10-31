import logging
import re

"""
osa_app_io.py - python file which contains user prompts and outputs
"""

logger = logging.getLogger(__name__)

#Splash message which should display when main is run
def display_splash():
    logger.info(f"***************************************")
    logger.info(f"***********OSA TEST APP V1.0***********")
    logger.info(f"***************************************")

def display_menu():
    resp = 0
    logger.info(f"Please make a selection:")
    logger.info(f"1. Change OSA Parameters.")
    logger.info(f"2. Capture an OSA trace.")
    logger.info(f"3. Perform automated scans.")
    logger.info(f"4. Quit")
    resp = input(f"\nYour selection: ")
    #Return the integer response if it's in the selection set, otherwise -1
    while True:
        if resp in ["1","2","3","4","5"]:
            return int(resp)
        else:
            resp = input(f"Invalid selection please try again!: ")

#Displays the current OSA settings
def display_osa_settings(settings: dict):
    logger.info(f"Current OSA Settings:")
    logger.info(f"1. Start Wavelength: {settings["start_wavelength"]}nm")
    logger.info(f"2. Stop Wavelength: {settings["stop_wavelength"]}nm")
    logger.info(f"3. Number of Points: {settings["num_points"]}")
    logger.info(f"4. Sweep Type: {settings["sweep_type"]}")

#Prompt the user to change an osa setting
def update_settings_io():
    logger.info(f"5. Don't change any settings")
    while True:
        resp = str(input(f"\nWhich setting would you like to change?: "))
        if resp in ["1","2","3","4","5"]:
            try:
                if int(resp) == 1:
                    reply = float(input(f"Please enter the start wavelength: "))
                elif int(resp) == 2:
                    reply = float(input(f"Please enter the stop wavelength: "))
                elif int(resp) == 3:
                    reply = float(input(f"Please enter the number of points: "))
                elif int(resp) == 4:
                    return (4,1)
                elif int(resp) == 5:
                    return (5,-1)
                return int(resp), reply
            except ValueError:
                logger.info(f"ERROR! Incorrect input, please try again...")
        else:
            resp = input(f"Invalid selection please try again!: ")

#Prompt the user for a folder name
def get_folder_name():
    folder_name = input(f"Please enter a folder name where the data files will be stored: ")

    #Remove any illegal characters from the folder name
    folder_name = _sanitize_folder_name(folder_name)
    return folder_name

#Removes illegal characters from the folder's name
def _sanitize_folder_name(name:str):
    #Replace spaces with underscores
    name = name.replace(" ","_")
    #Remove illegal characters:
    name = re.sub(r'[\\/:*?"<>|]', "", name)
    return name