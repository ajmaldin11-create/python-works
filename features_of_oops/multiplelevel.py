class mother:
    def dance (self):
        print("mother dance ")

class father:
    def coding(self):
        print("father coding")

class child(mother,father):
    def athlete(self):
        print("child athlete")

child_inheritance = child()
child_inheritance.athlete()
child_inheritance.coding()
child_inheritance.dance()