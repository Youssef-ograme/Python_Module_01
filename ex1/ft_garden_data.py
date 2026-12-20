class Plant:
    def __init__(self,name:str , height:float , age:int):
        self.name = name
        self.height = height
        self.age = age
    def print_Plant(self):
        print(f"{self.name.capitalize()}: {self.height}cm, {self.age} days old")

res = Plant("Rose",25,30)
res1 = Plant("Sunflower",80,45)
res2 = Plant("Cactus",15,120)

if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    res.print_Plant()
    res1.print_Plant()
    res2.print_Plant() 