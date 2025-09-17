# there are two ways to achieve abstraction in python.
# 1)Abstract class 
# 2)Interface  
#          
               # abstract class practice in python
# importing here ABC class and abstractmethod decorator from abc module
from abc import ABC, abstractmethod
class Car(ABC):
    def Show(self):   #normal method
        print("Every car have 4 wheels")
    @abstractmethod   #abstract method decorator
    def Speed(self):  #abstract method
        pass

    #abstract method has no body and its implementation is in child class

class Maruti(Car):   #child class
    def Speed(self):
        print("Maruti car speed is 100Km/Hr")

class Suzuki(Car):   #child class
    def Speed(self):
        print("Suzuki car speed is 80Km/Hr")
        
#abstact class object  can not be created that is why child class object is created
obj=Maruti()
obj.Show()
obj.Speed()

obj2=Suzuki()
obj2.Show()
obj2.Speed()