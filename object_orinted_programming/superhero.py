class superhero:
    name:str
    power:str
    universe:str
    def __init__(self,name,power,universe):
        self.name=name
        self.power=power
        self.universe=universe
    def display_attrs(self):
        print(f"name {self.name}, power {self.power}, universe {self.universe} ")

hero_instance1 = superhero("minnalmurali","run","basil")
hero_instance1.display_attrs()
