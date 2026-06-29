class notification:
    def send(self,message):
        print("sending notification",message)
class email(notification):
    def send(self,message):
        print("sending notification ",message)

class whatsup(notification):
    def send(self,message):
        print("sending notification whatsup",message)
email_instance = email()
email_instance.send("you win")
whatsup_instance = whatsup()
whatsup_instance.send("you win")