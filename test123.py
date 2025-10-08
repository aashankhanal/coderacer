#
#num1 = int(input("Enter first number: "))
#if num1 < 0:
#         print("Negative number")
#elif num1 > 0:
#         print("Positive number")
#else:
#         print("Zero")






#num = input("Enter a number: ")
#num = int(num)
#if num%2 == 0:
#       print("Even number")    
#else:
#       print("Odd number")




#num1 = float(input("Enter first number: "))
#num2 = float(input("Enter second number: "))
#num3 = float(input("Enter third number: "))
#if num1 >= num2 and num1 >= num3:
#         print("first number is the largest number")
#elif num2 >= num1 and num2 >= num3:
#         print("second number is the largest number")
#else:
#         print("third number is the largest number")






#name = input("Enter your name: ")
#if "a" in name or "e" in name  or "i" in name or "o" in name or "u" in name:
#         print("Your name contains vowel")
#elif "A" in  name or "E" in name or "I" in name or "O" in name or "U" in name:
#         print("Your name contains vowel")
#else:
#         print("Your name does not contain vowel")






#x = 5
#if x > 0 and x < 10:
#    print("x is a positive single-digit number")
#elif x > 0:
#    print("x is a positive number with multiple digits")
#else:
#    print("x is not a positive number")







#for i in range(10):
#    print("i :", i)
#sum = 0
#for i in range(10):
#    sum += i  
#print("Final sum :", sum) 






#sum = 0
#for i in range(10, 20):
#    if i % 2 == 1:
#        sum += i
#print("Final sum of odd numbers between 10 and 20 :", sum)






#for i in range(10,30,2): 
#    print("i :", i) 
#for i in range(11,30,2): 
#    print("i :", i) 






#name = "aashan"
#for i in name:
#     print(i)






#sum = 0
#i = 0 
#while i < 30:
#    if i % 2 == 0:
#        print(i)
#    sum += i
#    i += 1






#for x in range(10):
#    if x == 5:
#       
#        break
#    print("x :", x)






#for x in range(10):
#    if x == 5:
#       
#       continue
#    print("x :", x)    
#   
#   






#value = int(input("Enter a number and press 0 to exit and print sum: "))
#sum = 0
#while value != 0:
#    sum += value
#    value = int(input("Enter a number and press 0 to exit and print sum: "))
#print("Sum :", sum)






#sum = 0
#while True:
#    value = int(input("Enter a number and press 0 to exit and print sum: "))
#    if value == 0:
#        print("Exiting...")
#        break
#    sum += value
#print("Sum :", sum)





#i= "hello world"
#x = i[1]
#y = i[8]
#print (x)
#print (y)





#s = "hello world"
#x = s[6:]
#y = s[:7]
#print (y)





#s = "hello world"
#l = len(s)
#print (l)





#value = "hello world"
#for i in range(len(value)):
#    print(value[i])






#value = "hello world"
#i = 0
#while i < len(value):
#    print(value[i])
#    i += 1





#value = "hello world"

#print(value[0:5:2])



#palindrome 
#value = "hello world"
#print(value[::-1])
    




#value = input("Enter a name to check palindrome: ")
#if value == value[::-1]:
#    print("The given name is a palindrome")
#else:
#    print("The given name is not a palindrome")





#value = input("Enter a string: ")
#for i in range(len(value)):
#    print(str(i+1) + "=" + value[i])






#s ="#######################Hello World#######################" 
#s = s.strip("#")
#print(s)







#s = "hello#world"
#s = s.split("w")
#print(s)




#joining = ['hello', 'world']
#s = "###".join(joining)
#print(s)






#num1 = int(input("Enter first number: "))
#num2 = int(input("Enter second number: "))  
#result = num1 + num2
#print("The sum of {} and {} is" .format(num1, num2), result)







#numbers =[1,2,3,4,5]
#print(numbers[4])



#name = ['apple', 'banana', 'cherry']
#name.insert(1, 'orange')
#print(name)






#matrix = [
#    [1, 2, 3],
#    [4, 5, 6],
#    [7, 8, 9]
#]
#num1 = matrix[0]
#print(num1[0])
#num2 = matrix[1]
#print(num2[1])  
#num3 = matrix[2]
#print(num3[2])






#matrix = [
#    [1, 2, 3],  
#    [4, 5, 6],  
#    [7, 8, 9]
#]
#print(matrix[0][0])
#print(matrix[1][1])
#print(matrix[2][2])




#name = ['apple', 'banana', 'cherry']
#name.pop(1)
#print(name)




#numbers = [1, 2, 3, 4, 5]
#numbers.sort(reverse=True)
#print(numbers)





#fruits = ['apple', 'banana', 'cherry','ant']
#fruits.sort()
#print(fruits)





#matrix = [
#    [1, 2, 3],
#    [4, 5, 6],
#    [7, 8, 9]   
#]
#sum = 0
#for i in range(len(matrix)):
#    sum += matrix[i][i] 
#print("Sum of diagonal elements :", sum)






#num1 = {1,2,3,4,5}
#num2 = {4,5,6,7,8}
#num4 = {1,2,4,5}
#num3 = num1.difference(num2)
#num3 = num1 - num2
#print(num3)




#dictionarys
#my_dict = {
#    "name": "Aashan",
#    "age": 20,
#    "city": "Kathmandu"
#}
#
#
#
#
#mixed_dict = {
#   1: "one",
#   2: "two",
#   (1,2): "tuple"
#}





#my_dict = {
#    "name": "Aashan",
#    "age": 20,
#    "city": "Kathmandu"
#}
#print(my_dict["name"].upper())





#my_dict = {
#    "name": "Aashan",
#    "age": 20,
#    "city": "Kathmandu"
#}
#for x in my_dict:
#   print(my_dict[x])




#my_dict = { 
#    "firstname" : "Aashan",
#    "lastname" : "Khanal",
#}
#my_dict.clear()
#print(my_dict)
#for x in my_dict():
#   print(x)



#for x in my_dict.keys():
#   print(x)






#nested dictionary
#student = {
#    "name": "Aashan",
#    "age": 20,
#    "grades":{
#        "math": 90,
#        "science": 85,
#        "english": 88
#    },
#    "contact": {
#        "email": "abc@example.com",
#        "phone": "123-456-7890"
#    }
#}
#
#sum_grades = 0
#for x in student["grades"]:
#    sum_grades += student["grades"][x]
#print("Total grades :", sum_grades)
#student["total"] = sum_grades




#print(student["name"])
#print(student["grades"]["math"])
#print(student["contact"]["email"])





#student["age"] = 21
#student["grades"]["science"] = 95
#student["contact"]["address"] = "987-654-3210 main street"
#print(student)









#Type1 : No parameter and no return type
#def addition():
#   num1 = 20
#   num2 = 30
#   sum = num1 + num2
#   print("Sum :", sum)
#addition()





#Type2 : Parameter but no return type
#def addition(x,y):
#   sum = x + y
#   print("Sum :", sum)


#num1 = 20 
#num2 = 30
#addition(num1, num2)
#addition(100,200)







#Type3 : No parameter but return type
#def addition():
#   num1 = 20
#   num2 = 30
#   sum = num1 + num2
#   return sum
#result = addition()
#print("Sum :", result)








#Type4 : Parameter and return type
#def addition(x,y):
#   sum = x + y
#   return sum
#num1 = 20
#num2 = 30
#result = addition(num1, num2)
#print("Sum :", result)









#num1 = int(input("Enter first number: "))
#num2 = int(input("Enter second number: "))
#print("choose the operation you want to perform")
#print("1. Addition")
#print("2. Subtraction")
#print("3. Multiplication")
#print("4. Division")
#print("5. exit")
#operation = input("Enter the operation (1/2/3/4/5): ")
#def calculator(x, y, op):
#    if op == '1':
#        return x + y
#    elif op == '2':
#        return x - y
#    elif op == '3':
#        return x * y
#    elif op == '4':
#        if y != 0:
#            return x / y
#        else:
#            return "Error: Division by zero"
#    elif op == '5':
#        return "Exiting..."    
#    else:
#        return "Invalid operation"
#result = calculator(num1, num2, operation)
#print("Result:", result)









#line plot
#import matplotlib.pyplot as plt
#
#x = [1, 2, 3, 4, 5]
#y = [10, 20, 15, 25, 30]
#
#plt.plot(x, y, marker='o')
#plt.title('Line Plot')
#plt.xlabel('X-axis')
#plt.ylabel('Y-axis')
#
#plt.show()







#bar chart
#import matplotlib.pyplot as plt
#categories = ['A', 'B', 'C', 'D']
#values = [10, 24, 36, 18]
#
#plt.bar(categories, values, color='skyblue')
#plt.title('Bar Chart')
#plt.xlabel('Categories')
#plt.ylabel('Values')
#plt.show()







#histogram
#import matplotlib.pyplot as plt
#import numpy as np
#
#data = np.random.randn(1000)  # 1000 random values
#plt.hist(data, bins=30, color='purple', edgecolor='black')
#plt.title('Histogram')
#plt.xlabel('Value')
#plt.ylabel('Frequency')
#plt.show()








#scatter plot
#import matplotlib.pyplot as plt
#import numpy as np
#x = [1, 2, 3, 4, 5]
#y = [5, 20, 14, 32, 22]
#
#plt.scatter(x, y, color='red')
#plt.title('Scatter Plot')
#plt.xlabel('X')
#plt.ylabel('Y')
#plt.show()










#pie chart
#import matplotlib.pyplot as plt
#labels = ['Apple', 'Banana', 'Grapes', 'Mango']
#sizes = [30, 25, 25, 20]
#
#plt.pie(sizes, labels=labels)
#plt.title('Pie Chart')
#plt.axis('equal')  # Equal aspect ratio ensures pie is circular
#plt.show()






#box plot
#import matplotlib.pyplot as plt
#import numpy as np
#data = [7, 15, 13, 18, 30, 22, 25, 14, 20]
#
#plt.boxplot(data)
#plt.title('Box Plot')
#plt.ylabel('Values')
#plt.show()







#class Person:
#	def __init__(self, name, age):
#		self.name = name
#		self.age = age
#
#	def greet(self):
#		return f"Hello, my name is {self.name} and I am {self.age} years old."
#
## Creating instances (objects) of the Person class
#person1 = Person("Alice", 30)
#person2 = Person("Bob", 25)
## Accessing instance variables and calling methods
#print(person1.name) # Output: Alice
#print(person2.age) # Output: 25
#message = person1.greet()
#print(message)
# Output: Hello, my name is Alice and I am 30 years old.









#class Car:
#	wheels = 4  # Class attribute
#
#	def __init__(self, make, model):
#		self.make = make  # Instance attribute
#		self.model = model  # Instance attribute
#
## Accessing class attribute
#print(Car.wheels)  # Output: 4
#
## Creating instances of Car class
#car1 = Car("Toyota", "Camry")
#car2 = Car("Honda", "Accord")
#
## Accessing instance attributes
#print(car1.make)  # Output: Toyota
#print(car2.model)  # Output: Accord








#single inheritance
#class Animal:
#	def speak(self):
#		return "Animal speaks"
#
#class Dog(Animal):
#	def bark(self):
#		return "Dog barks"
#
## Dog inherits from Animal
#my_dog = Dog()
#print(my_dog.speak()) # Output: Animal speaks
#print(my_dog.bark())  # Output: Dog barks








#multiple inheritance
#class A:
#	def method_A(self):
#		return "Method A"
#
#class B(A):
#	def method_B(self):
#		return "Method B"
#
#class C(B):
#	def method_C(self):
#		return "Method C"
#
## C inherits from B, which inherits from A
#obj_C = C()
#print(obj_C.method_A()) # Output: Method A
#print(obj_C.method_B()) # Output: Method B
#print(obj_C.method_C()) # Output: Method C







#private methods and attributes
#class MyClass:
#	def __init__(self):
#		self._private_var = "Private attribute"
#
#	def _private_method(self):
#		return "This is a private method"
#
#obj = MyClass()
## Accessing "private" attribute and method (single underscore means protected, not truly private)
#print(obj._private_var)
## Output: Private attribute
#
#print(obj._private_method())
# Output: This is a private method 







#protected methods and attributes
#class MyClass:
#	def __init__(self):
#		self._protected_var = "Protected attribute"
#
#	def _protected_method(self):
#		return "This is a protected method"
#
#obj = MyClass()
##Accessing protected attribute and method (by convention)
#print(obj._protected_var)
#
##Output: Protected attribute
#
#print(obj._protected_method())
#Output: This is a protected method







#f = open("C:/Users/admin/OneDrive/Documents/GettingStarted/demofile.txt",mode="r")
#value = f.read()
#print(value)
#f.close()  




