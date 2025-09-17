                          #multiple Inheritance practice
         #In this inheritance we have multiple parent classes and only one child class
class Employee1:                   #parent1 class
    back="Oracle DB and Java"    
    def backened(self):
        print("Backened task implemented using:",self.back)

class Employee2:                  #parent2 class
    front="Html CSS and JavaScript"
    def frontend(self):
        print("Frontend task implemented using:",self.front)

class Teamleader(Employee1,Employee2): #child class
      def fullstack(self) : 
       print("Dynamic website created ...")
       # We create dhere child class object only in this way we can acces 
       # its own properties and iths both parent classs properties also
obj=Teamleader()
obj.backened()
obj.frontend()
obj.fullstack()