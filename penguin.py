class bird:
    def __init__(self):
        print("Ready")
    def who(self):
        print("It's a bird!")
    def fly(self):
        print("It wants to fly")
class penguin(bird):
    def __init__(self):
        super().__init__()
        print("The penguin is ready for liftoff")    
    def habitat(self):
        print("Penguins live in the Antarctic")
    def species(self):
        print("Penguins are avians")
png = penguin()
png.who()
png.fly()
png.habitat()
png.species()

print(issubclass(penguin,bird))