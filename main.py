class Animal:
  def __init__(self, species, environment):
    self.species = species
    self.environment = environment
    print("New Animal Found! " + self.species + " in the " + environment)

class Frog(Animal):
  def __init__(self, species, environment, sound):
    super().__init__(species, environment)
    self.sound = sound
  def speak(self):
    print(self.sound + " " + self.sound + " " + self.sound)

class Canine(Animal):
    def __init__(self, species, environment, pack):
        super().__init__(species, environment)
        self.pack = pack
    def howl(self):
        print("Awoooooooo")
    def identify(self):
        print("This wolf is a member of the " + self.pack + " pack")
        
class Bird(Animal):
    def __init__(self, species, environment, altitude):
        super().__init__(species, environment)
        self.altitude = altitude
    def soar(self, target_altitude):
        print("Flying from " + str(self.altitude) + " to a height of " + str(target_altitude))
        self.altitude = target_altitude
        

a1 = Animal("Mountain Goat", "Mountains")
print("\n")

# https://en.wikipedia.org/wiki/Hyloxalus_anthracinus
a2 = Frog("Hyloxalus anthracinus", "humid forests", "ribbit")
a2.speak()
print("\n")

# https://en.wikipedia.org/wiki/Black-backed_jackal
a3 = Canine("Lupulella mesomelas", "savanna", "The Red Pack")
a3.howl()
a3.identify()
print("\n")

# https://en.wikipedia.org/wiki/Black-backed_jackal
a3 = Canine("Lupulella mesomelas", "desert", "The Oasis Pack")
a3.howl()
a3.identify()
print("\n")

#https://en.wikipedia.org/wiki/Red-tailed_hawk
a4 = Bird("Buteo jamaicensis", "forest", 50)
a4.soar(100)
a4.soar(500)
a4.soar(20)
print("\n")
