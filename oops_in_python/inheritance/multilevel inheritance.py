               #practice of multilevel inheritance in python 

          # this inheritance has one parent class and multilevel child classes  .....
class Father:
 surname="Singh"
class Son(Father):
    def Show(self):
       print("Ankit",self.surname)
class GSon(Son):
    def Disp(self):
       print("Ankush",self.surname)
       
       """We created here only GSon class object cuz in this way we can access
         properties of  this class and also its parent classes also """
obj=GSon()
obj.Disp()
obj.Show()

