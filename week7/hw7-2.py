import sys

class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def get_info(self):
        pass

class Car(Vehicle):
    def __init__(self, brand, year, seat):
        super().__init__(brand, year)  
        self.seat = seat               

    def get_info(self):
        return f"Car: {self.brand}, Year: {self.year}, Seat: {self.seat}"

class Motorcycle(Vehicle):
    def __init__(self, brand, year, cc):
        super().__init__(brand, year)
        self.cc = cc                  

    def get_info(self):
        return f"Motorcycle: {self.brand}, Year: {self.year}, cc: {self.cc}"

class Bicycle(Vehicle):
    def __init__(self, brand, year, model):
        super().__init__(brand, year)
        self.model = model          
    def get_info(self):
        return f"Bicycle: {self.brand}, Year: {self.year}, Model: {self.model}"

def main():
    vehicles = [] 

    for line in sys.stdin:
        line = line.strip()  
        if not line:
            continue
        if line == "stop":
            break
        elif line == "print":
            for v in vehicles:
                print(v.get_info())
        else:
            parts = line.split()  
            v_type = parts[0]
            brand = parts[1]
            year = parts[2]
            extra_attr = parts[3]
            if v_type == "Car":
                vehicles.append(Car(brand, year, extra_attr))
            elif v_type == "Motorcycle":
                vehicles.append(Motorcycle(brand, year, extra_attr))
            elif v_type == "Bicycle":
                vehicles.append(Bicycle(brand, year, extra_attr))

if __name__ == "__main__":
    main()