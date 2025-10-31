class OSAContext():
    def __init__(self,logger):
        self.logger = logger
        #Set OSA to None to connect later
        self.osa = None