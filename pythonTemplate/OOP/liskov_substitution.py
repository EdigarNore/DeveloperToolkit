class Bird:
    def move(self):
        print("The bird is moving.")


class FlyingBird(Bird):
    def move(self):
        print("The bird is flying.")


class Penguin(Bird):
    def move(self):
        print("The penguin is swimming.")


def make_bird_move(bird):
    bird.move()


eagle = FlyingBird()
penguin = Penguin()

make_bird_move(eagle)
make_bird_move(penguin)
