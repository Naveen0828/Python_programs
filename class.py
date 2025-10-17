class Star:
    species = "Lion"  # Class attribute

    def __init__(self, name, aura):
        self.name = name  # Instance attribute
        self.aura = aura  # Instance attribute

Star1 = Star("Babuuu", 9999)  # Create an instance of Star
Star2 = Star("Balayyaaaa", "uncoutable")  # Create another instance of Star

print(Star1.name, Star1.aura, Star1.species)  # Access instance and class attributes
print(Star2.name, Star2.aura, Star2.species)  # Access instance and class attributes
print(Star.species)  # Access class attribute directly