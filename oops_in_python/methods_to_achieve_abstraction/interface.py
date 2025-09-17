#2)   second way to achieve abstraction in python is interface .

#In interface all methods are abstract and no any normal method is allowed.

from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def disp(self):
        pass
    @abstractmethod
    def show(self):
        pass

class Square(Shape):     #child class to implement abstract methods
    def disp(self):
        print("Square have 4 sides...")
    def show(self):
        print("All sides of square are same")
   

class Circle(Shape):      #child class to implement abstract methods
    
    def disp(self):
        print("Circle have no sides...")
    def show(self):
        print("All points of circle are equidistant from center")

#we create only child classes objects to call function
#  cuz we can not create abstractmethod class object

obj=Square()
obj.disp()
obj.show()
obj2=Square()
obj2.disp()
obj2.show()

