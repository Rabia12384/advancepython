#Creating a program  for a school to help the admin collect student fee data

       #taking input from the user
Student_name=input("Enter Student name:") 
Roll_Number=input("Enter roll number:")
Class=input("Enter Student Class:")
Monthly_fee=int(input("Enter monthly fee:"))
Months_paid=int(input("Enter no of Months fee paid:"))
      
      #calculating total amount and remaining fees
Total_Amount_paid=Monthly_fee*Months_paid 
print("Total Amount: ",Total_Amount_paid) 
Remaining_fee=Monthly_fee*(12-Months_paid)
print("Remaining fee:",Remaining_fee) 

     #display a fee receipt
print("\n---------fee receipt--------")   
print(f"Student name:{Student_name}")   
print(f"Roll Number:{Roll_Number}") 
print(f"Class of Student:{Class}") 
print(f"Monthly fee:{Monthly_fee}") 
print(f"No.of Months fee paid:{Months_paid}") 
print(f"Total Amount:{Total_Amount_paid}") 
print(f"Remaining fee:{Remaining_fee}") 