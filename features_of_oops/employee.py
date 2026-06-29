class employee:

    def __init__(self,name,id,department):
        self.name=name
        self.id=id
        self.depaertment=department

    def display(self):
         print(self.id,self.name,self.depaertment)

class developer(employee):
        def __init__(self, name, id, department,proramming_language,frame_work):
             super().__init__(name, id, department)
             self.programming_language=proramming_language
             self.frame_work=frame_work

        def display_developer(self):
             print(self.programming_language,self.frame_work)
developer_instance = developer("ajmal",10,"cs","py","ds")
developer_instance.display()
developer_instance.display_developer()
