class vehicle:

    def __init__(self, maxspeed, mileage):

        self.maxspeed = maxspeed
        self.mileage = mileage

modelX = vehicle(240, 80)

print(f"ModelX max speed: {modelX.maxspeed}")
print(f"ModelX mileage: {modelX.mileage}")