class Plant:
    def __init__(self,Name:str , Height:float , Age:int):
        self.Name = Name
        self.Height = Height
        self.Age = Age
    def show(self):
        print(f"{self.Name.capitalize()}: {round(self.Height,1)}cm, {self.Age} days old")

Plants = [Plant("rose",25.0,30)
          ,Plant("Oak",200.0,365)
          ,Plant("cactus",5.0,90)
          ,Plant("sunflower",80.0,45)
          ,Plant("fern",15.0,120)]
def main():
    for n in Plants:
       print("Created: ",end="")
       n.show()

if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    main()