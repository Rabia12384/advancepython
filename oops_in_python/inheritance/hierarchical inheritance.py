        # Hierarchical Inheritance practice  in python
# in this inheritance there is only one parent class and many child  classes
#  but each  child class individually inherit parent class.
class parent:
    surname="Ali" 
    def Show(self):
        print("My surname is",self.surname)
    
class child1(parent):
    def Disp(self):
        print("My name is Raheel",self.surname)
class child2(parent):
    def Out(self):
        print("My name is Adeel",self.surname)

obj1=child1()      #We created here child1 object by this we can access its own and parent properties
obj1.Disp()
obj1.Show()
obj2=child2()    #We created here child2 object by this we can access its own and parent properties
obj2.Out()
obj2.Show()

