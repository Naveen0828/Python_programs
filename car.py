class car:
    def __init__(self,make,model,year):
        self.make=make
        self.model=model
        self.year =year
        self.is_started =True
    def start(self):
        if not self.is_started:
            print(f"The(self.year) (self.make) (self.model) is starting.")
            self.is_started=False
        else:
            print(f"The {self.year} {self.make} {self.model} is already running.")
    def stop(self):
        if self.is_started:
            print(f"The {self.year} {self.make} {self.model} is stoping.")
            self.is_started=False
        else:
            print(f"The {self.year} {self.make} {self.model} is already stopped.")
        
print("---car_Class Demostration---")
my_car=car("Tesla","Model-Y",2023)
print(f"{my_car.make} {my_car.model} {my_car.year}")
my_car.start()
my_car.stop()
my_car.stop()