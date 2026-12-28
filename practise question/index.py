# Question 1

# text = "Room 12-B!"
# count = 0
# for char in text:
#     if char.isalpha():
#         count += 1
# print("letter =", count)  # Output: 5

# Question 2 
# string="Bus 24 at 9"
# letter = 0
# digit = 0
# space = 0
# for char in string:
#     if (char>="a" and char<="z") or (char>="A" and char<="Z"):
#         letter = letter + 1
#     elif (char.isdigit()):
#         digit = digit + 1 
#     else:
#         char == " "
#         space = space + 1

# print("digit = ",digit)
# print("letter = ",letter)                
# print("space = ", space)

# Question 3
# a = "Banana shake"
# count = 0
# for char in a:
#     if char =="a":
#         count = count + 1
# print( "total number of a in this string is ",count)        

# Question 4 
# a = input("enter a word : " ).lower()
# count = 0
# for char in a:
#     if char in {'a','i',"e","o","u"}:
    # if (char == "a" or char == "e" or char == "i" or char == "i" or char == "u" ): dono tarika se likh sakta h
#         count = count + 1
# print(count)        


# Question 5
# a = input("enter a word : " ).lower()
# count = 0
# for char in a:
#     if char.isalpha() and char not in {'a','i',"e","o","u"}:
    # if (char == "a" or char == "e" or char == "i" or char == "i" or char == "u" ): dono tarika se likh sakta h
#         count = count + 1
# print("total number of consonants are",count)      


# Ouestion 6
# a = "AbC-12xYz"
# uppercase = 0
# lowercase = 0
# for char in a:
#     if (char>="a" and char <="z"):
#         lowercase= lowercase+ 1
#     if (char >= "A" and char<="Z"):
#         uppercase=uppercase+1
# print("total number of uppercase words are : ",uppercase)        
# print("total number of lowercase words are : ",lowercase)

# Question 7
# a = "Gate 4: Open!".lower()
# consonant=0
# vovel=0
# for char in a:
#     if  char.isalpha() and  char in {"a","e","i","o","u"}:
#         vovel = vovel + 1
#     if char.isalpha() and char not in {"a","e","i","o","u"}:
#         consonant= consonant + 1
# print("total number of vovel is : ",vovel)        
# print("total number of consonant is : ",consonant)


# Question 8
# a = "Code_Lab42X"
# uppercase = 0
# lowercase = 0
# for char in a:
#     if (char>="a" and char <="z"):
#         lowercase= lowercase+ 1
#     if (char >= "A" and char<="Z"):
#         uppercase=uppercase+1
# print("total number of uppercase words are : ",uppercase)        
# print("total number of lowercase words are : ",lowercase)

# Question 9
# a=[120, 80,50, 100]
# total = 0
# for i in a:
#     total = total + i
# print("total is ",total)



# wait for the second approach

# a = map(int,input("enter a list").split())
# total = 0
# for i in a:
#     total = total + i
# print("total is ",total)



# Question 10
# even=0
# odd=0
# a = [0 ,3, 8, 5, 10, 12]
# for i in a:
#     if i%2==0:
#         even=even+1 
#     if i%2==1:
#         odd=odd+ 1
# print("even : ",even)
# print("odd : ",odd)            


# Question 11
# count = 0
# list = [4 ,2 ,4 ,7 ,4 ,8]
# for i in list:
#     if i == 4:
#         count = count + 1
# print("target integer count is ",count)        

# second approach koi bhi integer ko target kar na ho to 
# count = 0
# numbers = [4, 2, 4, 7, 4, 8]

# target = int(input("Enter target: "))

# for i in numbers:
#     if i == target:
#         count = count + 1

# print("target integer count is", count)




# Question 12
# temperature= [-3, 4, 0, 9, -1]
# a=0
# highest=float("-inf")
# lowest=float("inf")
# for i in temperature:
#     if i>=highest:
#         highest= i
#     if i<=lowest:
#         lowest=i 
# print(highest)
# print(lowest)           


# second wali approch jada aasan h isma sif index se comapre kar na h 
# meathod 2

# temperature= [-3, 4, 0, 9, -1]
# highest=int(temperature[0])
# lowest=int(temperature[0])
# for i in temperature:
#     if i>= highest:
#         highest = i
#     if i <= lowest:
#         lowest = i    
# print(highest)
# print(lowest)        
# print(highest - lowest)

# Question 13
# count = 0
# list = [18, 24, 21, 24, 19, 24]
# highest=int(list[0])
# for i in list:
#     if i > highest:
#         highest = i    
# print(highest)
# print(list.count(highest))        


# approach 2 this is the best version isma do baar loop islia laga kyoki count upper wala number ka hsiab sse manipulate ho raha 
# tha is aak loop se highest nikala fir dusra loop se check kar lia ki karna kay ha

# count = 0
# list = [18, 24, 21, 24, 19, 24]
# highest=int(list[0])
# for i in list:
#     if i > highest:
#         highest = i    

# for i in list:
#     if i == highest:
#         count = count + 1

# print(highest)
# print(count)




# # approch 3 is of AI
# numbers = [18, 24, 21, 24, 19, 24]

# highest = max(numbers)
# count = 0

# for i in numbers:
#     if i == highest:
#         count = count + 1

# print("Most visitors =", highest)
# print("Number of days =", count)


# Question 14


# list=[150, 120, 180, 120, 160]
# lowest=int(list[0])
# count=0
# for i in list:
#     if i <lowest:
#         lowest = i
# for i in list:
#     if i == lowest:
#         count = count + 1    
# print("lowest price = ",lowest)
# print("ticket = ",count ) 
# 
# bhoot jada dhayan i= lowest matt kar dena always lowest = i bhoot jada farak aata ha



# Question 15
# list = [145, 160, 155, 160, 148]
# longest_jump= int(list[0])
# count = 0
# for i in list:
#     if i > longest_jump:
#         longest_jump = i
# for i in list :
#     if i == longest_jump:
#         count = count + 1
# print("longest_jump ",longest_jump)
# print("count = ",count)        



# Question 16
# list =[58, 54, 56, 54, 60, 54]
# count = 0
# fastest_time=int(list[0])
# for i in list :
#     if i < fastest_time:
#         fastest_time = i
# for i in list:
#     if i == fastest_time:
#         count = count + 1
# print("fastest time ",fastest_time)
# print("count = ",count)       
                


# Question 17
# set1= {9, 3 ,9 ,1, 3, 5}
# a=list(set1)
# a.sort()
# for i in a:
#     print(i , end = " ")

# Yaad rakh na bhai list wala meathod isma aasa hua ki aak variable list ko set ma dala and then sort fir to loop laga ka value nikal li




# Qouestion 18
# set2 = {"Pune", "Surat", "Pune" ,"Kalol" ,"Surat"}
# print(len(set2))


# meathod 2

# cities = {"Pune", "Surat", "Pune" ,"Kalol" ,"Surat"}
# print("Cities =", len(cities))



# Question 19
# seats = {5, 9 ,12, 15}
# target = int(input())

# if target in seats:
#     print("Booked")
# else:
#     print("Available")


# Question 20
# count = 0
# b=set()

# a=["10","20","10","30","20","10"]
# for i in a:
#     c=len(b)
#     b.add(i)
#     if c == len(b):
#         count+=1
# print(count)



# Question 21


# setA={"chess" ,"music" ,"cricket"}
# setB={"music" ,"dance", "chess", "chess"}
# C = setA.intersection(setB)
# print(len(C))


# Question 22


# setA={11 ,12, 13, 12}
# setB={13 ,14 ,15}
# print(len(setA.union(setB)))


# Question 23


# setA={41 ,42 ,41 ,43 ,42 ,44 ,45}
# print("total number of reader = ",len(setA))


# Question 24

# target=int(input("enter a number"))
# setA={701 ,703 ,707, 709}
# if target in setA:
#     print("present")
# else:
#     print("pending")   
# 
# 
#  

# Question 31

# tupple=(14, 8 ,20 ,9)
# first,*middle,last=tupple
# print(first)
# print(last)




# Question 32


# A=(15, 8 ,2026)
# first,middle,last=A
# print("day = ",first)
# print("month = ",middle)
# print("year = ", last)


# Question 33


# A=(4 ,7 ,2 ,8 ,9)
# print(A[0:3:1])



# Question 34


# count = 0
# A = (7, 8, 9, 8, 6, 8)
# target=8
# for i in A:
#     if target == i:
#         count=count+ 1
# print("pairs =",count)        


# Question 35


# A=(20, 40, 60, 40)
# target=40
# if target in A:
#         print("Index = ",A.index(target))
# else:
#         print("-1")    



# Question 36
# tuple=(32 ,25 ,29 ,25, 31)
# shortest=tuple[0]
# count=0
# for i in tuple:
#     if i<shortest:
#       shortest = i  
# for i in tuple:
#     if shortest == i:       
#         count = count + 1
# print("shortest time =",shortest)
# print("diliveries = ",count)


# Question 25


# student=['Riya','Aman', 'Neha']
# marks=[78, 91 ,84]
# data={}
# for i in range(len(student)):
#     data[student[i]]=marks[i]
# print(data.get("Neha","not found"))


# Approach --> sab sa phala list ma data store kara fir lenght ka hisab se loop chalaya thne data = marks[i] and then data kar k jo dictionary baai thi usma value store karai then print kara dia data


# Question 29


# color = "red blue red green blue red".split()
# data={}
# for i in color:
#     if i in data:
#         data[i] += 1
#     else:
#         data[i]=1           
# for i in data:
#     print(i,"=",data[i])        
      


# Question 30


# a="Asha Ravi Asha Mira Ravi Asha".split()
# data={}
# for i in a:
#     if i in data:
#         data[i] += 1
#     else :
#         data[i]=1
# print(f'votes = ',data.get("Ravi"))            


# Question 28


# names = "Ira Dev Noor".split()
# scores = "75 88 93".split()

# students = {}

# for i in range(len(names)):
#     students[names[i]] = int(scores[i])

# highest_score = 0
# highest_name = ""

# for name, score in students.items():
#     if score > highest_score:
#         highest_score = score
#         highest_name = name

# print(highest_name, highest_score)



# question 27


# products = input().split()
# quantities = input().split()

# stock = {}

# for i in range(len(products)):
#     stock[products[i]] = int(quantities[i])

# product, received = input().split()

# stock[product] = stock[product] + int(received)

# print(stock[product])