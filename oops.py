# class Calculator:
#     num=100


#     #consturctor name should be __init__
#     #constructors name should be __init__(self)


#     #default constructor
#     # def __init__(self):
#     #     print("Inside constructor")


#     #In Python, you cannot have multiple constructors like in Java or C++ ❌
#     #When you define the second __init__, it overwrites the first one.
    
    
#     #parameterized constructor
#     def __init__(self, a=0,b=0):
#         self.firstNum=a
#         self.secondNum=b
#         #self keyword is mandatory to declare instance variables
#         print("Inside parameterized constructor")
    
#     def add(self):
#         return self.firstNum + self.secondNum + Calculator.num

#     def getData(self):
#         print("Inside getData method")

# cal = Calculator()  #Create an object of Calculator class
# cal.getData()
# print(cal.num)
# cal2 = Calculator(10,20)  #Create an object of Calculator class
# result = cal2.add()
# print("Addition:", result)  #age=25



#-------------------STrings and Types--------------------
# str="Hello, World!"
# str1='Python Programming'
# str2='Python'
# print(str[1]) #e
# print(str1[0:6]) #Python
# print(str+" "+str1) #Hello, World! Python Programming
# print(str2 in str1) #True
# print(len(str1)) #18
# print(str1.lower()) #python programming
# print(str1.upper()) #PYTHON PROGRAMMING
# var=str.split(",")
# print(var) #['Hello', ' World!']
# print(var[0]) #Hello
# vaar=' Akshaya  '
# print(vaar)
# print(vaar.strip()) #Akshaya
# print(vaar.replace("A","*")) # akshaya
# print(vaar.lstrip()) #Akshaya
# print(vaar.rstrip()) # Akshaya


# class BasicCalculator:
#     def __init__(self,a=0,b=0):
#         self.a=a
#         self.b=b
    
#     def Addition(self):
#         return self.a+self.b
    
#     def Substration(self):
#         return self.a-self.b
    
#     def Multiplication(self):
#         return self.a*self.b
    
#     def Division(self):
#         return self.a/self.b
    
# cal=BasicCalculator(10,5)
# print(f"Addition: {cal.a} + {cal.b} = {cal.Addition()}")
# print(f"Substration: {cal.a} - {cal.b} = {cal.Substration()}")
# print(f"Multiplication: {cal.a} * {cal.b} = {cal.Multiplication()}")
# print(f"Division: {cal.a} / {cal.b} = {cal.Division()}")
    

def CalculateAverage(num1,num2,num3):
    return (num1+num2+num3)/3

print(CalculateAverage(10,20,30))