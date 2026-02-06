import pandas as pd

def load_name_mappings():
    drivers = pd.read_csv("data/raw/drivers.csv")
    constructors = pd.read_csv("data/raw/constructors.csv")

    driver_map = dict(zip(drivers.driverId, drivers.surname))
    constructor_map = dict(zip(constructors.constructorId, constructors.name))

    return driver_map, constructor_map