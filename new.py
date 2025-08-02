print("hello world") #string set of character s
ages = [45,23,34,21] #variable (name value)
empName = ["sint jame", "john deo", "jane deo", "julie andrew"] #list (array) of string
fruNumbers = [1,2,3,4,5,6,7,8,9,10,"rice Beans"] #list (array) of number

# print("the name of this employer is " + empName + "He" + mess ) #//concatination exp
print(f"welcome {empName[1]} you are {ages[1]}year of Age") #concatination formated string
print(fruNumbers);
print(ages);

for num in empName:
    print(f"{num} is an employee")
for num in ages:
    print(f"{num} old")
    
    
    
    
    
    
empName.append("samuel") #adding new employee to the end of list
empName.insert(2, "ebube") #inserting new employee to the list at index 2
empName.remove() #removing employee at index 3
empName.remove("jane deo") #removing employee by name
print(empName) #priting the list after adding new employee

#append insert pop remove len
name = ["john","jane","julie","smit","june"] #list of names
name = input("enter your name:") #input from user
print(f"hello {name}, welcome to the python world") #printing the input from user
#if mess == 45:
#    print(f"true")
#elif mess == 32:
#    print(f"true")
#else:
#    print(f"false")
#for i = 0, i <=0, i++:
#for i in range(1,11):
#    print(i)
#for num in range(1,13):
 #   print(f"{num} times multiplication table")
  #  for i in range(1,13):
  #      print(f"{num} * {i} = {num * i}")  
        

