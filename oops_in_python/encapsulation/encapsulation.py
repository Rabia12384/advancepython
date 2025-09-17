               # Encapsulation practice in python 
#in encapsulation  variables and functions are defined together in a
#  class but variables are private or protected or both
class Number:
    _a=10
    __b=20
    def Show(self):
        print("a=",self._a)
        print("b=",self.__b)
obj=Number()
obj.Show()
print(obj._a)    #here we acccess protected member outside of class through  its object

print(Number._a)  #here we acccess protected member outside of class through  its class name

#print(obj.__b)     here we try to access private member through object
                    # outside of class but it gives error

#print(Number.__b)  here we try to access private member through class name
                    # outside of class but it gives error