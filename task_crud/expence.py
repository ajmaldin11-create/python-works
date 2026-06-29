class expense:
    def __init__(self):
        self.expenses=[]

    def post(self,**kwargs):
        self.expenses.append(kwargs)
        print("expense has been updated")

    def get(self):
        print(self.expenses)

    def retrieve(self,id=None):
        data=[e for e in self.expenses if e["id"]==id][0]
        print(data)

    def put(self,id=None,**kwargs):
        expense=[e for e in self.expenses if e["id"]==id][0]
        expense.update(kwargs)
        print("expense has been updated")

    def delete(self,id=None):
        expense=[e for e in self.expenses if e["id"]==id][0]
        self.expenses.remove(expense)
        print("expense has been deleted")



expense_instance=expense()
expense_instance.post(id=1,amount=500,category="food",location="trissur",date="21-06-2026")
expense_instance.post(id=2,amount=1000,category="travel",location="palakkad",date="22-06-2026")
expense_instance.post(id=3,amount=300,category="shopping",location="malappuram",date="23-06-2026")
expense_instance.get()
expense_instance.retrieve(id=1)
expense_instance.put(id=1,amount=700)
expense_instance.delete(id=2)
expense_instance.get()