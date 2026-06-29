class parent:
    def car(self):
        print("thar")
class child(parent):
    def scooter(self):
        print("activa")
child_instance=child()
child_instance.scooter()
child_instance.car()