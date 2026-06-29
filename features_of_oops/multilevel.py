class grandparents:
    def properties(self):
        print( "grandparents properties...")
class parents(grandparents):
    def house(self):
        print("parents house......")
class child(parents):
    def socialmedia(self):
        print("child social media....")
child_instance = child()
child_instance.socialmedia()
child_instance.house()
child_instance.properties()
