class expencetracker:
    def __init__(self,name,phone,email):
        self.name=name
        self.phone=phone
        self.email=email
        self.expence=list()

    def add_expence(self,name=None, amount=None, period=None,):
        self.expence.append({"name":name, "amount":amount, "period":period})

    def list_expence(self):
        print(self.expence)

    def summary(self):
        all_amount = [log["amount"] for log in self.expence]
        print(sum(all_amount))
        period_sumarry = {}
        for log in self,self.expence:
            period = log["period"]
            amount = log["amount"]
            if period in period_sumarry:
                period_sumarry[period]+=amount
            else:
                period_sumarry[period]=amount
        print("period type summary",period_sumarry)
        

expence_tracker_instance = expencetracker("chipu",9633698962,"chipu@gmail.com")
expence_tracker_instance . add_expence(name="upi",amount=50000,period="mornging")
expence_tracker_instance . add_expence(name="liqiud",amount=4000,period="evenging")
expence_tracker_instance . add_expence(name="bank transfer",amount=60000,period="night")
expence_tracker_instance . add_expence(name="upi",amount=1000000,period="mornging")
expence_tracker_instance . add_expence(name="liquid",amount=50000000,period="night")
    


expence_tracker_instance.list_expence()
expence_tracker_instance.summary()