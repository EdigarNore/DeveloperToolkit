
class Dog:

    def make_sound(self):
        return "Bark"


class Cat:

    def make_sound(self):
        return "Meow"


class Cow:

    def make_sound(self):
        return "Moo"


def animal_sound(animal):
    print(animal.make_sound())


dog = Dog()
cat = Cat()
cow = Cow()

animal_sound(dog)
animal_sound(cat)
animal_sound(cow)
