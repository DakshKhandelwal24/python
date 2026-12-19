# #1

# person={
#     "name":"Asha",
#     "age":19
# }
# print(person)


# #2

# details={
#     "name":"Ravi",
#     "city":"pune"
# }
# print(details["city"])


# #3

# product={
#     "item":"pen",
#     "price":10
# }
# product["price"]=15
# print(product)


# #4

# student={
#     "name":"meena"
# }
# student["course"]="Python"
# print(student)


# #5

# color={
#     'red': '#f00', 'green': '#0f0', 'blue': '#00f'
# }
# color.pop("green")
# print(color)


# #6

# details={'Math': 90, 'Science': 85, 'English': 88}
# for ch,chr in details.items():
#     print(ch,chr)


# #7

# student={'name': 'Arun', 'age': 20}
# print(student.get("address","unknown"))

# #8

# items={'book': 120, 'pen': 15, 'bag': 500}
# total=0
# for ch in items.values():
#     total+=ch
# print(total)    


# #9

# a={'a': 1, 'b': 2}
# b={'b': 5, 'c': 3}
# (a.update(b))
# print(a)
   

# #10

# words = input("Enter words: ")

# count = {}

# for word in words:
#     if word not in count:
#         count[word] = 1
#     else:
#         count[word] += 1

# print(count)

# #11

# max=0
# topper=""
# details={'Asha': 82, 'Ravi': 95, 'Mina': 88}
# for ch,chr in details.items():
#     if chr>max:
#         max=chr
#         topper=ch
# print(topper,max)


# #12

# student={'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
# print(student['Asha']['Math'])


# #13

# data = {'Asha': 101, 'Ravi': 102, 'Mina': 103}

# new_data = {}

# for key, value in data.items():
#     new_data[value] = key

# print(new_data)


# #!4

# products={'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
# for ch,chr in products.items():
#     if chr>=60:
#         print(ch)







# # student={"name": "asha","age":19}
# # print(student)
# # a={
# #     "name":"asha"
# #     "age" : 19
# # }
# import math

# num = 29

# if num <= 1:
#     is_prime = False
# else:
#     is_prime = True
#     for i in range(2, math.isqrt(num) + 1):
#         if num % i == 0:
#             is_prime = False
#             break

# if is_prime:
#     print(f"{num} is a prime number")
# else:
#     print(f"{num} is not a prime number")


# student={"name":"ravi","city":"pune"}
# print(student["city"])


# p={'item': 'pen', 'price': 10}
# p['price']=15
# print(p)

# a={"name":"mina",}
# a["cource"]="python"
# print(a)

# a={'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
# a.pop("green")
# print(a)
# subject={'Math': 90, 'Science': 85, 'English': 88}
# for ch,chr in subject.items():
#     print(ch,chr)
# words = input("Enter words: ")

# count = {}

# for word in words:
#     if word not in count:
#         count[word] = 1
#     else:
#         count[word] += 1

# print(count)




# names= input("enter any word of your choice :- ")

# count={}
# for name in names:
#     if name not in count:
#         count[name] = 1
#     else:
#         count[name] +=1

# print(count)

# Problem Statement: Given two dictionaries, combine them and print the result. If a key appears in both, use the value from the second dictionary. Input: