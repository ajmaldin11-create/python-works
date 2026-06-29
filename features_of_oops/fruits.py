class fruits:
    def __init__(self,name):
        self.name=name
    def display(self):
        print(self.name)

class apple(fruits):
    def __init__(self, name,colour,taste):

        super().__init__(name)
        self.colour=colour
        self.taste=taste
    
    def display_apple(self):
        print(self.taste,self.colour)
def_apple_instance=apple("apple","red","sweet")
def_apple_instance.display()
def_apple_instance.display_apple()