class person:
    def walk(self):
        print("person is walking")

    def talk(self):
        print("person is talking")

class teacher(person):
    def teach(self):
        print("teacher is tearchingn a student")


class student(person):
    def study(self):
        print("student studing")


t = teacher()
t.walk()
t.talk()

s = student()
s.study()
s.talk()
s.walk()


