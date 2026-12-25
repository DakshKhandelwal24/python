# QUESTION 1
# Create a dictionary with a student's name, roll_no, course and city. Print all keys using keys() and all values using values().

# student={
#    "name" : "Daksh Khandelwal",
#    "roll_no" : 45,
#    "course" : "Btech",
#    "city" : "neenuch" 
# }
# # for i in student:
# print(student.keys())
# print(student.values())

# Question 2
# data={
#         "India": "New Delhi",
#     "USA": "Washington, D.C.",
#     "France": "Paris",
#     "Japan": "Tokyo",
#     "Australia": "Canberra"
# }
# for key,value in data.items():
# # print("countries :",data.items())
#     print(key,value)

# Question 3
# book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}
# print(book.get("title"),book.get("author"),book.get("pulisher","not available"))

# Question 4
# shopping_cart={
#     "Apple": 5,
#     "Banana": 10,
#     "Milk": 2,
#     "Bread": 3
# }
# print("Shopping Cart:", shopping_cart)
# shopping_cart.clear()
# print("Shopping Cart:", shopping_cart)

# Question 5
# marks = {
#     "Python": 85,
#     "HTML": 90,
#     "CSS": 88,
#     "JavaScript": 92,
#     "Mathematics": 80
# }

# print("Student Marks:", marks)
# total=0
# c=0
# h=0
# l=100
# for value in marks.values():
#     total=(total)+value
#     c+=1
#     if h<value:
#         h=value
#     if l>value:
#         l=value    
# print(total)
# print(total/c)
# print(h)
# print(l)


# Question 6
# products = {
#     "laptop": 55000,
#     "mouse": 600,
#     "keyboard": 1200,
#     "headphones": 2500,
#     "monitor": 14000
# }

# for key,value in products.items():
#     name=input("enter the name to check")
#     if name== key:
#         print(f'{key}  price is {products.get(key)}')
#     else:
#         print("product is not listed")

# QOuestion 7
# fruits = {"Apple": 120, "Banana": 50, "Mango": 90}
# for key,value in fruits.items():
#     name=input("enter a name to check")
#     price=int(input("enter a pprice to check"))
#     if name==key:
#         if price==value:
#          print("accepted for both price and lactop")
#         else:
#           print("fruit is checked but not price") 
#     else:
#        print("fruit name is not accepted")    

# QUestion 8
# count = 0
# employees = {
#     "Rahul": 250000,
#     "Amit": 30000,
#     "Priya": 350000,
#     "Neha": 28000,
#     "Karan": 40000
# }
# for key,value in employees.items():
#     if value>40000:
#         count+=1
# print(f'no.of employee earning more than 40000 are {count}')        


# Question 9
# even=""
# odd=""
# numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}
# for key,value in numbers.items():
#     if value%2==0:
#         even+=str(value)+" "
        
#     else:
#         odd+=str(value)+" "
# print(even,odd ,sep="\n")


# Question 10
# total=0
# price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
# quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}
# for key,value in price:
#     total= total + value
#     print(value)


# price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
# quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}


# print(f'total revenue of pen{price.get("Pen")*quantity_sold.get("Pen")},')
# print(f'total revenue of notebook{price.get("Notebook")*quantity_sold.get("Notebook")},')
# print(f'total revenue of Bag{price.get("Bag")*quantity_sold.get("Bag")},')
# print(f'total revenue of Bottle{price.get("Bottle")*quantity_sold.get("Bottle")},')
# a= price.get("Pen")*quantity_sold.get("Pen")
# b=price.get("Notebook")*quantity_sold.get("Notebook")
# c=price.get("Bag")*quantity_sold.get("Bag")
# d=price.get("Bottle")*quantity_sold.get("Bottle")
# total = a + b + c + d
# print(total, sep=" ")


# Question 11

# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }

# for name, marks in students.items():
#     print("\nStudent:", name)

#     total = 0
#     highest_score=0

#     for subject, score in marks.items():
#         print(subject, ":", score)

#     for score in marks.values():
#         total = total + score
        

#     percentage = (total / 300) * 100

#     print("Total Marks:", total)
#     print("Percentage:", percentage, "%")


# Question 12

# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }

# highest_total = 0
# topper = ""

# for name, marks in students.items():
#     total = 0

#     for score in marks.values():
#         total = total + score

#     if total > highest_total:
#         highest_total = total
#         topper = name

# print("Student with highest marks:", topper)
# print("Highest Total Marks:", highest_total)

# Question 13
# total = 0
# products = {
#     "Laptop": 10,
#     "Mouse": 25,
#     "Keyboard": 15,
#     "Monitor": 8,
#     "Headphones": 20
# }
# for key,value in products.items():
#     if value > 10:
#         print(key, value)

# for value in products.values():
#     total = total + value
# print(f'total stock of all items is {total}')        


# Questiion 14

# contacts = {
#     "Rahul": "9876543210",
#     "Aisha": "9876543211",
#     "Meena": "9876543212",
#     "Rohan": "9876543213"
# }

# while True:

#     match input("""
#     ----- CONTACT MENU -----
#     1. Search a contact
#     2. Show all names
#     3. Show all contacts
#     4. Delete all contacts
#     5. Exit

#     Enter your choice: 
#     """):

#         case "1":
#             name = input("Enter name: ")
#             print(contacts.get(name, "Contact not found"))

#         case "2":
#             print(contacts.keys())

#         case "3":
#             print(contacts.items())

#         case "4":
#             contacts.clear()
#             print("All contacts deleted!")

#         case "5":
#             print("Exiting program...")
#             break

#         case _:
#             print("Invalid choice!")












