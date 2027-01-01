# Question 1 


# number=int(input("enter a number"))
# if number< 10000000 :
#     if "420" in str(number):
#         print("caught")
#     else:
#         print("escaped")    
# else:
#     print("number is greater than constraint")        


# Question 2


# string=input("enter a string").strip().lower()
# result=""
# number=""
# letter=""

# for i in string:
#     if i.isalpha():
#         if letter:
#             result=  letter * int(number) + result

#         letter=i 
#         number=""   

#     else:
#         num=num + i
# result = letter*int(number) + result

# print(result)









string = input("enter a string").strip().lower()
result = ""
number = ""
letter = ""

for i in string:
    if i.isalpha():
        if letter:
            result = result + letter * int(number)

        letter = i
        number = ""

    else:
        number = number + i

result = result + letter * int(number)

print(result)