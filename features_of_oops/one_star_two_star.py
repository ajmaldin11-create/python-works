class calculator:
    def eval(self,*args,**kwargs):
        if kwargs["operand"]=="+":
            print(sum(args))
        elif kwargs["operand"]=="*":
            result= 1
            for num in args:
                result=result*num
            print(result)
        elif kwargs ["operand"]=="min":
            return min(args)
        elif kwargs ["operand"]=="max":
            return max(args)
calculator_instance=calculator()
calculator_instance.eval(10,20,30,operand="+")
calculator_instance.eval(10,20,30,operand="+")
calculator_instance.eval(10,20,30,operand="min")
calculator_instance.eval(10,20,30,operand="max")