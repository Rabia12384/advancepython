
                   #single Inheritance Practice
                     
class A:            #parent class
    num1 = int(input("Enter First Number:"))
    num2 = int(input("Enter Second Number:"))
    def Add(self):
        print("Addition:",self.num1+self.num2)
    def Sub(self):
        print("Subtraction:",self.num1-self.num2)

class B(A):     #child class
    def Mul(self):
        print("Multiplication:",self.num1*self.num2)
    def Div(self):
        print("Division:",self.num1/self.num2)
    def Rem(self):
        print("Reminder:",self.num1 % self.num2)
        
obj=B()       #child class object by it we can access child and parent class properties
obj.Add()
obj.Sub()
obj.Mul()
obj.Div()
obj.Rem()