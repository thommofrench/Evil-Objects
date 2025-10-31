class Evil_Object:
    def __init__(self, id, level):
        self.id = id
        self.level = level

    def Evil_display(self):
        print(f"Evil Id: {self.id}, Evil Base Level: {self.level}")

class Evil_Entity(Evil_Object):
    def __init__(self , id, level, name, power):
        super().__init__(id, level)
        self.name = name
        self.power = power

    def Evil_announce(self):
        print(f"Evil Id: {self.id}, Evil Level: {self.level}, Evil Name: {self.name}, Evil Power: {self.power}")


if __name__ == "__main__":

    Serpent = Evil_Object(id="Evil Serpent", level=3)
    Dragon = Evil_Object(id="Evil Dragon", level=10)

    Serpent.Evil_display()
    Dragon.Evil_display()

    Red_Belly = Evil_Entity(name="Red Belly", power="Black Hole Strike", id=Serpent.id, level=Serpent.level + 25)
    King_Brown = Evil_Entity(name="King B", power="Hyper Death", id=Serpent.id, level= Serpent.level + 30)

    Bearded_Dragon = Evil_Entity(name="Brown Beardo", power="Flame Thrower", id=Dragon.id, level=Dragon.level + 18)
    Water_Dragon = Evil_Entity(name="Yung W.D.", power="Flash Flood", id=Dragon.id, level=Dragon.level + Red_Belly.level)

    Angry_water_bottle = Evil_Entity(name= "MT Frank", power="Micro-plasitcs", id= "Evil Water Bottle", level=5)

    Red_Belly.Evil_announce()
    King_Brown.Evil_announce()
    Bearded_Dragon.Evil_announce()
    Water_Dragon.Evil_announce()

    Angry_water_bottle.Evil_announce()
    Angry_water_bottle.Evil_display()

    objects = [Serpent, Dragon]
    ob_id = str(input("Enter Evil Object ID to display: "))
    for obj in objects:
        if obj.id == ob_id:
            obj.Evil_display()
            break
        else:
            print("No Evil Object with that ID found.")
    


