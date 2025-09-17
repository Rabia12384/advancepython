     #method overriding: in which parent and child class have same 
# signatures(method name and their parameters names and parameter order)
class A:            #parent class
    def Disp(self):
        print("This is parent class function")

class B(A):         #child class
    def Disp(self):
        super().Disp()  #to call parent class method in child class method
        print("This is child class function")
obj=B()  
obj.Disp()  