from plugin_system.plugin_loader import autodetect_devices

def main():
    print("***********OSA TEST APP V1.0***********")
    
    osa = autodetect_devices(package="osa_plugins",type="osa")
    
    while osa == None:
        resp = input(f"No OSA Found! Would you like to try again (y/n)?: ")
        if resp == 'y' or resp == 'Y':
            osa = autodetect_devices(package="osa_plugins",type="osa")
        else:
            break        
   

if __name__ == "__main__":
    main()