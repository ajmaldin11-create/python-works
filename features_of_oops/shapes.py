class shape:
    
    def __init__(self,name):
        self.name=name
class square(shape):
    def __init__(self,name,edge):
        super().__init__(name)
        self.edge=edge
    def display_sqare(self):
        print(self.name,self.edge)
square_instance = square("square",4)
square_instance.display_sqare()
