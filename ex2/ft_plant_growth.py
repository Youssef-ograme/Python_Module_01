class Plant:
    def __init__(self,Name:str , Height:float , Age:int):
        self.Name = Name
        self.Height = Height
        self.Age = Age
    def show(self):
        print(f"{self.Name.capitalize()}: {round(self.Height,1)}cm, {self.Age} days old")
    def grow(self):
        self.Height += 0.8
    def age(self):
        self.Age += 1

def main():
    res = Plant("rose" , 25 , 30)
    buffer_total = res.Height
    res.show()
    for n in range (1,8):
        print(f"=== Day {n} ===")
        res.grow()
        res.age()
        res.show()
    total = res.Height - buffer_total 
    print(f"Growth this week: {round(total,2)}")

if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    main()