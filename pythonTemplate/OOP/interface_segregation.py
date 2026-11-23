from abc import ABC, abstractmethod


class Programmer(ABC):
    @abstractmethod
    def write_code(self):
        pass


class Designer(ABC):
    @abstractmethod
    def design_interface(self):
        pass


class SoftwareDeveloper(Programmer):
    def write_code(self):
        print("Writing Python code...")


class UIUXDesigner(Designer):
    def design_interface(self):
        print("Designing a user interface...")


developer = SoftwareDeveloper()
designer = UIUXDesigner()

developer.write_code()
designer.design_interface()
