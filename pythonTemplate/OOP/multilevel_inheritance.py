
class Person:

    def introduce(self):
        print("I am a person.")


class Student(Person):

    def study(self):
        print("I am studying Computer Science.")


class GraduateStudent(Student):

    def conduct_research(self):
        print("I am conducting research.")


student = GraduateStudent()

student.introduce()
student.study()
student.conduct_research()
