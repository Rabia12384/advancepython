              #method overloading is a type of polymorphism in
#   which class contain multiple methods of same name but  with different number of parameter

class A:
    def Show(self):
        print("Welcome")


    def Show(self,first_name=''):
        print("Welcome",first_name)


    def Show(self,first_name='',last_name=''):
        print("Welcome",first_name,last_name)
obj=A()
obj.Show()
obj.Show("John")
obj.Show("John","Doe")


           #0r we can do the same program in this manner
class A:           
  def Show(self,first_name='',last_name=''):
        print("Welcome",first_name,last_name)
obj=A()
obj.Show()
obj.Show("John")
obj.Show("John","Doe")
