class dietlens:
    def __init__(self,name,age,weight,height,gender):
        self.name = name
        self.age = age
        self.weight= weight
        self.height = height
        self.gender = gender
        self.food_logs = list()
    def add_food_logs(self,name = None, calorie = None, meal_type = None):
        self.food_logs.append({"name":name,"calorie":calorie,"meal_type":meal_type})
    def list_food_logs(self):
        print(self.food_logs)
    def summary(self):
        all_calories= [log["calorie"] for log in self.food_logs]
        print(sum(all_calories))  
        meal_sumarry = {}
        for log in self.food_logs:
            meal_type= log["meal_type"]
            calorie = log ["calorie"]
            if meal_type in meal_sumarry:
                meal_sumarry[meal_type]+=calorie
            else:
                meal_sumarry[meal_type]=calorie
        print("meal type summary",meal_sumarry)

diet_lens_instance = dietlens("subi",22,85,125,"male") 

diet_lens_instance.add_food_logs(name="puttu",calorie=180,meal_type="break_fast")

diet_lens_instance.add_food_logs(name="dosa",calorie=180,meal_type="break_fast")

diet_lens_instance.add_food_logs(name="fried_rice",calorie=180,meal_type="lunch")



diet_lens_instance.list_food_logs()
diet_lens_instance.summary()


###expence tracker name phone email add transaction list transscation summry
