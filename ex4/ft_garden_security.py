class Plant:
    def __init__(self,Name:str , Height:float , Age:int):
        self.Name = Name
        self.Height = Height
        self.Age = Age
    def show(self):
        print(f"{self.Name.capitalize()}: {round(self.Height,1)}cm, {self.Age} days old")
    def set_height(self, Value):
        if Value < 1:
            print(f"{self.name}: Error, height can't be negative Height update rejected")
        else:
            self.Height = Value
    def get_age(self , Value):
        if Value < 1:
            print(f"{self.name}: Error, age can't be negative Age update rejected")
        else:
            self.Age = Value
 
check_plant = Plant("rose",-19,30)
def main():
    print("Plant created: ",end="")
    check_plant.show()
    check_plant.set_age()
    check_plant.set_height()

if __name__ == "__main__":
    print("=== Garden Security System ===")
    main()