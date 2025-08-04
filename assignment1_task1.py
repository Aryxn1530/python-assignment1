#ASSIGNMENT 1 Task1

num1 = float(input("Enter The First Number: "))
num2 = float(input("Enter The Second Number: "))

addition = num1+num2
substraction = num1-num2
multiplication = num1*num2

if num2 !=0:
    devision = num1/num2
else:
    devision = "can not devide by zero"
    
print("\n -----RESULTS------")
print("Addition",addition)
print("Substraction",substraction)
print("Multiplication",multiplication)
print("Devision",devision)