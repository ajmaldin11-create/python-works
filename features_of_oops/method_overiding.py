class parent:
    def bike(self):
        print("activa")
    
    def car(self):
        print("celerio")

class child(parent):
    def bike(self):
        print("interceptoer")

    def car(self):
        print("thar")
        
child_instance=child()
child_instance.bike()
child_instance.car()
